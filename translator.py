"""
Core translation engine for the LinkedIn Translator application.
Transforms mundane everyday statements into exaggerated, corporate-style
LinkedIn posts using dynamic templates, humorous topic recognition,
and randomized slot-filling.
"""

import random
import re
from typing import Dict, List, Optional, Tuple

import config
from templates import (
    CEIO_EMOJIS,
    CRINGE_EMOJIS,
    GENERAL_HASHTAGS,
    JUSTIFICATIONS,
    GRATITUDES,
    FUTURE_ASPIRATIONS,
    CALL_TO_ACTIONS,
    LINKEDIN_EMOJIS,
    MODE_FORMATTERS,
    MODE_HASHTAGS,
    OPENERS,
    TOPIC_PATTERNS,
)
from utils import sanitize_input, validate_input


class BaseTranslator:
    """
    Abstract/base translator interface.
    Allows easy swapping between the local rule-based template engine
    and future AI API-driven engines (such as Gemini, OpenAI, etc.).
    """

    def translate(self, text: str, mode: str) -> str:
        raise NotImplementedError("Subclasses must implement translate()")


class LocalTemplateTranslator(BaseTranslator):
    """
    High-variety local template translation engine.
    Uses topic keyword recognition, grammatical transformation of input,
    and randomized slot-filling to generate hilarious LinkedIn parody posts.
    """

    def __init__(self):
        self._last_generation: Optional[str] = None

    def _detect_topic(self, text: str) -> Optional[Dict]:
        """
        Scans user input against predefined comedic topic patterns.
        
        Args:
            text (str): Normalized user statement.
            
        Returns:
            Optional[Dict]: Matching topic dictionary, or None if unmatched.
        """
        lower_text = text.lower()
        words = set(re.findall(r"\b\w+\b", lower_text))

        for topic_key, data in TOPIC_PATTERNS.items():
            for kw in data["keywords"]:
                # Check for single word or multi-word phrase match
                if " " in kw:
                    if kw in lower_text:
                        return data
                else:
                    if kw in words:
                        return data
        return None

    def _convert_to_action_phrase(self, text: str) -> str:
        """
        Transforms a first-person statement into a gerund/action phrase.
        e.g., "I walked to the store" -> "walking to the store"
        e.g., "I baked a cake" -> "baking a cake"
        
        Args:
            text (str): Raw statement.
            
        Returns:
            str: Action-oriented phrase suitable for insertion.
        """
        cleaned = text.strip().rstrip(".!?,")
        
        # Remove leading "I am", "I was", "I have", "I did", "I"
        lower = cleaned.lower()
        patterns_to_strip = [
            (r"^i am\s+", ""),
            (r"^i was\s+", ""),
            (r"^i have\s+", ""),
            (r"^i had\s+", ""),
            (r"^i did\s+", ""),
            (r"^i just\s+", ""),
            (r"^i\s+", ""),
            (r"^today i\s+", ""),
            (r"^today,\s*i\s+", ""),
            (r"^yesterday i\s+", "")
        ]
        
        processed = cleaned
        for pat, repl in patterns_to_strip:
            if re.search(pat, processed, flags=re.IGNORECASE):
                processed = re.sub(pat, repl, processed, flags=re.IGNORECASE)
                break
        
        # Verb transformation dictionary for common past tense and everyday actions
        verb_map = {
            "ate": "eating and enjoying",
            "eat": "eating",
            "drank": "drinking",
            "drink": "drinking",
            "slept": "sleeping and resting",
            "sleep": "sleeping",
            "woke": "waking up and starting",
            "wake": "waking up",
            "walked": "walking",
            "walk": "walking",
            "ran": "running",
            "run": "running",
            "watched": "watching",
            "watch": "watching",
            "bought": "buying and picking up",
            "buy": "buying",
            "cleaned": "cleaning and organizing",
            "clean": "cleaning",
            "made": "making and preparing",
            "make": "making",
            "did": "completing",
            "do": "handling",
            "went": "heading over to",
            "go": "going to",
            "fixed": "fixing and resolving",
            "fix": "fixing",
            "built": "building and setting up",
            "build": "building",
            "read": "reading through",
            "wrote": "writing and completing",
            "write": "writing",
            "finished": "finishing and delivering",
            "finish": "finishing",
            "started": "starting and initiating",
            "start": "starting",
            "organized": "organizing and sorting",
            "organize": "organizing",
            "submitted": "submitting and delivering",
            "submit": "submitting",
            "brushed": "taking care of",
            "cooked": "cooking and preparing",
            "talked": "catching up and talking with",
            "listened": "listening to",
            "scrolled": "reading and browsing through",
            "played": "playing and enjoying",
            "exercised": "working out and exercising",
            "studied": "studying and reviewing"
        }
        
        first_word = processed.split()[0].lower() if processed.split() else ""
        if first_word in verb_map:
            rest = " ".join(processed.split()[1:])
            return f"{verb_map[first_word]} {rest}".strip()
        
        # If already starts with a gerund (e.g., "running")
        if first_word.endswith("ing"):
            return processed
            
        # Fallback to understandable action wrapper
        return f"taking the time to: {cleaned}"

    def _select_hashtags(self, mode: str, topic_data: Optional[Dict]) -> List[str]:
        """
        Selects 3 to 7 varied, non-repetitive hashtags combining mode, topic, and general sets.
        
        Args:
            mode (str): Active translation mode.
            topic_data (Optional[Dict]): Matching topic if any.
            
        Returns:
            List[str]: Shuffled list of 3-7 hashtags.
        """
        candidates: List[str] = []
        
        # 1. Mode-specific hashtags
        if mode in MODE_HASHTAGS:
            candidates.extend(MODE_HASHTAGS[mode])
            
        # 2. Topic-specific hashtags if available
        if topic_data and "hashtags" in topic_data:
            candidates.extend(topic_data["hashtags"])
            
        # 3. General hashtags
        candidates.extend(GENERAL_HASHTAGS)
        
        # Deduplicate while preserving general pool
        unique_candidates = list(dict.fromkeys(candidates))
        
        # Choose 3 to 7 randomly
        target_count = random.randint(4, 6)
        target_count = min(target_count, len(unique_candidates))
        
        return random.sample(unique_candidates, target_count)

    def _select_emojis(self, mode: str) -> List[str]:
        """
        Picks a set of thematic emojis suitable for the chosen mode.
        
        Args:
            mode (str): Active translation mode.
            
        Returns:
            List[str]: Sampled list of emojis.
        """
        if mode == config.MODE_MAX_CRINGE:
            pool = CRINGE_EMOJIS
        elif mode == config.MODE_CEO:
            pool = CEIO_EMOJIS
        else:
            pool = LINKEDIN_EMOJIS
            
        # Select 4 distinct emojis
        return random.sample(pool, min(4, len(pool)))

    def translate(self, text: str, mode: str = config.DEFAULT_MODE) -> str:
        """
        Translates a casual statement into an exaggerated LinkedIn post.
        
        Args:
            text (str): User input string.
            mode (str): Generation mode (from config.AVAILABLE_MODES).
            
        Returns:
            str: Generated LinkedIn post text.
            
        Raises:
            ValueError: If input text fails validation.
        """
        is_valid, error_msg = validate_input(text, config.MAX_INPUT_LENGTH)
        if not is_valid:
            raise ValueError(error_msg)

        cleaned_text = sanitize_input(text)
        topic_match = self._detect_topic(cleaned_text)

        # Determine action description
        if topic_match:
            # 50% chance to use the humorous corporate description, 50% action title
            action_desc = random.choice([
                topic_match["action_title"],
                topic_match["corporate_desc"]
            ])
            # Use topic-specific parody gratitude if available, or blend with general
            gratitude_choice = random.choice([
                topic_match["parody_gratitude"],
                random.choice(GRATITUDES)
            ])
        else:
            action_desc = self._convert_to_action_phrase(cleaned_text)
            gratitude_choice = random.choice(GRATITUDES)

        # Select mode-specific or fallback opener
        mode_openers = OPENERS.get(mode, OPENERS[config.MODE_CLASSIC])
        opener = random.choice(mode_openers)

        # Select filler components
        justification = random.choice(JUSTIFICATIONS)
        future = random.choice(FUTURE_ASPIRATIONS)
        cta = random.choice(CALL_TO_ACTIONS)
        emojis = self._select_emojis(mode)
        hashtags = self._select_hashtags(mode, topic_match)

        # Get formatter for mode
        formatter = MODE_FORMATTERS.get(mode, MODE_FORMATTERS[config.MODE_CLASSIC])

        # Format complete post
        post = formatter(
            opener=opener,
            action=action_desc,
            justification=justification,
            gratitude=gratitude_choice,
            future=future,
            cta=cta,
            emojis=emojis,
            hashtags=hashtags
        )

        self._last_generation = post
        return post

    def regenerate(self, text: str, mode: str = config.DEFAULT_MODE) -> str:
        """
        Regenerates an alternate version of the post for the same input.
        Ensures variation by forcing a new random pass.
        
        Args:
            text (str): User input string.
            mode (str): Generation mode.
            
        Returns:
            str: A freshly regenerated LinkedIn post.
        """
        # Re-invoking translate uses freshly sampled random slots
        return self.translate(text, mode)


# ============================================================================
# Future AI Integration Placeholder Class
# ============================================================================
class OptionalAITranslator(BaseTranslator):
    """
    Placeholder for future AI API integration (e.g., Google Gemini API).
    Demonstrates clean separation of concerns and open-closed principle.
    """

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key
        self._fallback_engine = LocalTemplateTranslator()

    def translate(self, text: str, mode: str = config.DEFAULT_MODE) -> str:
        if not self.api_key:
            # Gracefully fallback to local template engine when no API key is supplied
            return self._fallback_engine.translate(text, mode)
        
        # When an API key is provided in a future release:
        # 1. Call Gemini API endpoint
        # 2. Format with prompt engineering for the selected mode
        # 3. Return the AI-generated text
        raise NotImplementedError("Direct AI API call will be configured in v2.0.")
