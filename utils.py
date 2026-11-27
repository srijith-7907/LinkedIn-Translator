"""
Utility functions for the LinkedIn Translator application.
Provides helper routines for clipboard management, string sanitization,
text metrics calculation, and input validation.
"""

import re
import tkinter as tk
from typing import Optional, Tuple


def copy_to_clipboard(text: str, root_widget: Optional[tk.Misc] = None) -> bool:
    """
    Copies the provided text to the operating system clipboard.
    
    Tries native Tkinter root clipboard methods first. If a root widget is passed,
    it uses it; otherwise it safely instantiates a temporary hidden Tk instance.
    
    Args:
        text (str): The text string to copy.
        root_widget (Optional[tk.Misc]): Existing Tk/CustomTkinter widget to access clipboard.
        
    Returns:
        bool: True if copying succeeded, False otherwise.
    """
    if not text:
        return False

    try:
        if root_widget is not None:
            root_widget.clipboard_clear()
            root_widget.clipboard_append(text)
            root_widget.update()  # Required to finalize clipboard persistence on Windows
            return True
        else:
            temp_root = tk.Tk()
            temp_root.withdraw()
            temp_root.clipboard_clear()
            temp_root.clipboard_append(text)
            temp_root.update()
            temp_root.destroy()
            return True
    except Exception as exc:
        print(f"[Warning] Native clipboard write failed: {exc}")
        # Fallback to pyperclip if installed
        try:
            import pyperclip
            pyperclip.copy(text)
            return True
        except ImportError:
            pass
        return False


def sanitize_input(text: str) -> str:
    """
    Cleans up user input by trimming redundant whitespace and normalizing lines.
    
    Args:
        text (str): Raw string from user input box.
        
    Returns:
        str: Sanitized, single-line or cleanly separated string.
    """
    if not text:
        return ""
    # Strip per line, collapse internal spaces/tabs, then rejoin
    cleaned_lines = [re.sub(r"[ \t]+", " ", line).strip() for line in text.strip().splitlines()]
    rejoined = "\n".join(cleaned_lines)
    # Collapse 3 or more consecutive newlines into 2
    return re.sub(r"\n{3,}", "\n\n", rejoined)


def validate_input(text: str, max_length: int = 1500) -> Tuple[bool, str]:
    """
    Validates user input before translation.
    
    Args:
        text (str): Input text to check.
        max_length (int): Maximum allowable character count.
        
    Returns:
        Tuple[bool, str]: (is_valid, error_or_warning_message)
    """
    cleaned = sanitize_input(text)
    if not cleaned:
        return False, "Please enter an everyday statement or achievement first!"
    if len(cleaned) > max_length:
        return False, f"Input is too long ({len(cleaned)} characters). Please keep it under {max_length}."
    return True, ""


def calculate_metrics(text: str) -> Tuple[int, int]:
    """
    Calculates word count and character count of a given text.
    
    Args:
        text (str): The text to evaluate.
        
    Returns:
        Tuple[int, int]: (word_count, character_count)
    """
    if not text:
        return 0, 0
    words = text.split()
    return len(words), len(text)
