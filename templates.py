"""
Phrase collections, template structures, buzzwords, emojis, and hashtags
for the LinkedIn Translator engine.

Written in clear, understandable, professional English that mirrors authentic
LinkedIn posts: technical, milestone-driven, properly spaced, and humorously
elevating everyday moments into inspiring career achievements.
"""

# ============================================================================
# 1. EMOJIS AND HASHTAG COLLECTIONS
# ============================================================================

LINKEDIN_EMOJIS = [
    "🚀", "🌟", "🎯", "🙌", "💼", "📈", "🏆", "🤝", 
    "✨", "🔥", "🎉", "🌱", "💡", "👏", "🧠", "☕", 
    "📊", "👔", "🥂", "💪", "🥇", "💯", "🧗‍♂️", "🌍"
]

CRINGE_EMOJIS = ["🔥", "💯", "⚡", "💪", "📈", "🚀", "🏆", "🎯", "🧠"]

CEIO_EMOJIS = ["👔", "📈", "🌐", "💼", "🎯", "📊", "🤝", "💡"]

GENERAL_HASHTAGS = [
    "#PersonalGrowth",
    "#Leadership",
    "#ContinuousLearning",
    "#ProfessionalDevelopment",
    "#CareerMilestones",
    "#Productivity",
    "#WorkLifeBalance",
    "#DailyHabits",
    "#Consistency",
    "#AchievementUnlocked",
    "#Grateful",
    "#OnwardsAndUpwards",
    "#SuccessMindset",
    "#Inspiration",
    "#TimeManagement",
]

MODE_HASHTAGS = {
    "Classic LinkedIn": [
        "#CareerJourney", "#MilestoneUnlocked", "#ProfessionalGrowth",
        "#ProudMoment", "#LeadershipMatters", "#LifelongLearner"
    ],
    "Overenthusiastic LinkedIn": [
        "#Unstoppable", "#EnergyUnlimited", "#BigWins", "#LevelUp",
        "#CrushingIt", "#GameChanger", "#NextLevelEnergy"
    ],
    "Corporate Jargon Overload": [
        "#Synergy", "#Deliverables", "#OperationalEfficiency",
        "#Scalability", "#KPIs", "#StrategicAlignment", "#AgileWorkflows"
    ],
    "Humble Brag": [
        "#StayHumble", "#GratefulHeart", "#Humbled",
        "#SmallWins", "#QuietGrind", "#KeepGrowing"
    ],
    "Inspirational Story": [
        "#LifeLessons", "#MotivationDaily", "#OvercomingOdds", "#Storytelling",
        "#BelieveInYourself", "#NeverGiveUp", "#GrowthMindset"
    ],
    "CEO Mode": [
        "#ExecutiveLeadership", "#CompanyCulture", "#VisionAndStrategy",
        "#SustainableGrowth", "#HighPerformance", "#LeadershipTips"
    ],
    "Maximum Cringe": [
        "#Hustle247", "#GrindNeverStops", "#RiseAndGrind", "#DisciplineOverMotivation",
        "#AlphaMindset", "#Winning", "#ConsistencyIsKey"
    ]
}

# ============================================================================
# 2. VOCABULARY ARRAYS (SLOT-FILLING POOLS)
# Clear, authentic, understandable English with professional LinkedIn tone
# ============================================================================

OPENERS = {
    "Classic LinkedIn": [
        "I am thrilled to share an exciting milestone today:",
        "Reflecting on a simple but important accomplishment:",
        "Another milestone unlocked in my journey:",
        "Proud to share a quick personal update from today:",
        "Taking a moment to celebrate a small win today:"
    ],
    "Overenthusiastic LinkedIn": [
        "🚨 STOP SCROLLING! 🚨 This is huge:",
        "HOLD ONTO YOUR SEATS! 🔥 Today is a day I will never forget:",
        "I literally have chills typing this right now! ✨",
        "BOOM! 💥 Another massive win in the books:",
        "ARE YOU READY FOR THIS?! 🚀 Because today marks an incredible moment:"
    ],
    "Corporate Jargon Overload": [
        "Following careful bandwidth planning and team alignment:",
        "In our ongoing pursuit of operational excellence and sprint deliverables:",
        "Applying agile workflows and priority management to today's goals:",
        "To optimize daily workflow and ensure seamless execution:"
    ],
    "Humble Brag": [
        "I normally never post personal updates here, but my mentors encouraged me to share this:",
        "I hesitated to post this out of humility, but if this inspires even one person today:",
        "Still processing this moment... I never thought I'd be celebrating this:",
        "A quiet reminder that small beginnings lead to meaningful progress:"
    ],
    "Inspirational Story": [
        "Someone once told me: 'Focus on the daily habits, and the results will follow.' Today proved that.",
        "Success isn't built in flashy moments. It's built in quiet, daily dedication.",
        "A colleague asked me recently: 'How do you build real momentum?' It made me reflect on today.",
        "Most people only see the final result. They don't see the daily discipline behind it."
    ],
    "CEO Mode": [
        "Executive leadership insight of the day:",
        "True leadership isn't about complicated plans; it's about executing the fundamentals:",
        "From an executive perspective, sustainable growth begins with daily discipline:",
        "Reflecting on culture, daily habits, and team execution today:"
    ],
    "Maximum Cringe": [
        "5:00 AM wake up. Cold glass of water. Zero excuses. 🧠⚡",
        "While most people are waiting for motivation, I am building discipline. ⚡",
        "They said consistency was overrated. Who's laughing now? 🔥",
        "Locking in while others are making excuses. Here's what winning looks like:"
    ]
}

JUSTIFICATIONS = [
    "Consistency is everything. Small daily habits compound over time into meaningful long-term success.",
    "This experience reinforced my belief that when you focus on the process, great results follow naturally.",
    "True growth comes from showing up every day, staying disciplined, and stepping outside your comfort zone.",
    "Taking ownership of the small things is what separates average performance from true excellence.",
    "This milestone is a reminder that daily focus and steady progress always beat occasional bursts of effort.",
    "Staying focused on priorities and executing with intent makes all the difference in a demanding environment."
]

GRATITUDES = [
    "A heartfelt thanks to my mentors, teammates, and friends for their constant support and encouragement.",
    "None of this would be possible without the incredible community and colleagues who back me up every day.",
    "Forever grateful to my network for continuously inspiring me to learn, improve, and stay grounded.",
    "Huge appreciation to everyone who cheered me on and shared valuable feedback along the way.",
    "Special thanks to the mentors and leaders who set the standard for daily discipline and teamwork."
]

FUTURE_ASPIRATIONS = [
    "Looking forward to carrying this momentum into the rest of the week and tackling new challenges!",
    "Excited for what lies ahead. This is just one step on a long journey of continuous learning and growth.",
    "Committed to refining these habits, raising the bar, and continuing to deliver value every day.",
    "Onwards and upwards! The journey continues, and I am eager to keep learning and contributing.",
    "Ready to embrace the next milestone with renewed focus, energy, and determination."
]

CALL_TO_ACTIONS = [
    "What's a small win you celebrated this week? Let's discuss in the comments below! 👇",
    "How do you stay consistent with your daily goals? I'd love to hear your approach! 💬",
    "Agree? Repost this if it resonated with your daily routine! 🔄",
    "What's one habit that has made the biggest difference in your productivity? Let's connect! 🤝",
    "Drop a comment with your thoughts—consistency or intensity? Let's talk! 💡"
]

# ============================================================================
# 3. CONTEXT-AWARE TOPIC PARODY DICTIONARY
# Understandable, relatable, yet humorously professional interpretations!
# ============================================================================

TOPIC_PATTERNS = {
    "food": {
        "keywords": ["ate", "eat", "eating", "food", "lunch", "dinner", "breakfast", "meal", "pizza", "burger", "snack", "sandwich", "cooking", "cooked"],
        "action_title": "taking time out of a busy schedule to prioritize nutrition and recharge",
        "corporate_desc": "stepping away from the desk for a mindful meal and fueling up for the afternoon sprint",
        "parody_gratitude": "A heartfelt shoutout to farmers, chefs, delivery workers, and local food providers who keep professionals fueled and energized every single day.",
        "hashtags": ["#WorkLifeBalance", "#SelfCareInTech", "#ProductivityHabits", "#MindfulEating"]
    },
    "sleep": {
        "keywords": ["woke up", "wake up", "waking up", "sleep", "slept", "sleeping", "bed", "alarm", "morning", "nap", "napped", "rested"],
        "action_title": "prioritizing a healthy sleep routine and mental recovery",
        "corporate_desc": "investing in proper rest and mental clarity to ensure sustained focus and high energy",
        "parody_gratitude": "A special appreciation for quality rest. In a fast-paced culture that often glorifies burnout, taking care of your well-being is a true productivity superpower.",
        "hashtags": ["#WorkLifeBalance", "#MentalClarity", "#SustainableSuccess", "#WellnessAtWork"]
    },
    "assignment": {
        "keywords": ["assignment", "homework", "submitted", "exam", "test", "studied", "study", "project", "presentation", "thesis", "quiz"],
        "action_title": "delivering a key project deliverable ahead of deadline",
        "corporate_desc": "synthesizing requirements and successfully completing an important project deliverable",
        "parody_gratitude": "A huge thank you to study partners, mentors, and the team for their collaboration—and to deadlines for keeping the focus sharp.",
        "hashtags": ["#ProjectManagement", "#MilestoneUnlocked", "#TimeManagement", "#Teamwork"]
    },
    "water": {
        "keywords": ["water", "drank", "drinking", "hydrated", "hydration", "glass of water"],
        "action_title": "building healthy daily habits and staying hydrated during deep work sprints",
        "corporate_desc": "taking a pause during a focused work session to stay hydrated and refreshed",
        "parody_gratitude": "Sometimes the simplest habits make the biggest difference in our energy, concentration, and daily productivity.",
        "hashtags": ["#HealthyHabits", "#WellnessAtWork", "#PeakPerformance", "#DailyFocus"]
    },
    "coffee": {
        "keywords": ["coffee", "latte", "espresso", "cappuccino", "brew", "caffeine"],
        "action_title": "powering up for a high-impact sprint with a fresh cup of coffee",
        "corporate_desc": "kicking off a productive morning with clear priorities and a solid cup of coffee",
        "parody_gratitude": "Shoutout to local baristas and coffee roasters everywhere—fueling ideas, brainstorming sessions, and productive sprints daily.",
        "hashtags": ["#MorningRoutine", "#FocusTime", "#ProductivitySprint", "#CoffeeAndCode"]
    },
    "dog": {
        "keywords": ["dog", "puppy", "walked dog", "walk the dog", "pet", "cat", "kitten"],
        "action_title": "stepping outdoors for an afternoon walk and fresh perspective",
        "corporate_desc": "taking a short outdoor break with my dog to reset mental focus between tasks",
        "parody_gratitude": "Taking short screen breaks and moving outdoors is one of the best ways to boost problem-solving and return to work with a fresh perspective.",
        "hashtags": ["#WorkLifeBalance", "#MentalWellbeing", "#FreshPerspectives", "#TakeABreak"]
    },
    "email": {
        "keywords": ["email", "emailed", "sent an email", "inbox", "slack", "replied", "message", "texted"],
        "action_title": "aligning on key priorities and keeping communications clear across teams",
        "corporate_desc": "streamlining project communication and clearing out critical messages before the day ends",
        "parody_gratitude": "Clear and timely communication keeps projects on track and ensures that team members stay fully aligned.",
        "hashtags": ["#CommunicationSkills", "#TeamAlignment", "#EffectiveTeamwork", "#Productivity"]
    },
    "clean": {
        "keywords": ["clean", "cleaned", "dishes", "laundry", "vacuum", "sweep", "tidied", "tidy", "trash", "garbage"],
        "action_title": "organizing the workspace and maintaining a clean environment for focused work",
        "corporate_desc": "decluttering the physical environment to build clarity and focus for upcoming tasks",
        "parody_gratitude": "A clean, organized environment truly leads to a clear mind. Small daily organization habits keep productivity high.",
        "hashtags": ["#WorkspaceGoals", "#OrganizationSkills", "#FocusMode", "#DailyDiscipline"]
    },
    "code": {
        "keywords": ["code", "coding", "bug", "git", "commit", "push", "programming", "script", "developer", "typo"],
        "action_title": "debugging critical logic and optimizing our software workflow",
        "corporate_desc": "tracking down an elusive bug and ensuring clean, stable code in our application",
        "parody_gratitude": "Grateful to open-source maintainers, documentation authors, and teammates who make problem-solving and debugging a rewarding journey.",
        "hashtags": ["#SoftwareEngineering", "#ProblemSolving", "#DeveloperLife", "#ContinuousImprovement"]
    },
    "nothing": {
        "keywords": ["nothing", "lazy", "couch", "slacked", "procrastinated", "chilled", "relaxed", "netflix", "scrolling", "youtube"],
        "action_title": "taking an intentional break to recharge and prevent burnout",
        "corporate_desc": "disconnecting completely to rest, recharge mental bandwidth, and reset for the week ahead",
        "parody_gratitude": "Grateful for the reminder that intentional rest is not a waste of time—it is a vital requirement to do your best work.",
        "hashtags": ["#BurnoutPrevention", "#RestAndRecharge", "#MentalHealthMatters", "#SustainablePace"]
    }
}

# ============================================================================
# 4. STRUCTURED MODE TEMPLATES
# Authentic LinkedIn paragraph spacing (generous whitespace & clean bullet points)
# ============================================================================

def format_classic(opener, action, justification, gratitude, future, cta, emojis, hashtags):
    """Classic LinkedIn: balanced, authentic spacing, inspirational milestone style."""
    return f"""{opener} {emojis[0]}

Today, I took a decisive step forward by {action}.

{justification}

{gratitude}

{future} {emojis[1]}

{cta}

{' '.join(hashtags)}"""


def format_overenthusiastic(opener, action, justification, gratitude, future, cta, emojis, hashtags):
    """Overenthusiastic: high energy, celebratory, but clean and clear English."""
    return f"""{opener} {emojis[0]}{emojis[1]}

BIG WIN TODAY! 🎉 I officially achieved:
👉 {action.capitalize()} 👈

{justification} Every bit of effort and daily focus made this possible! {emojis[2]}

{gratitude}

We are just getting started! Excited to keep this momentum going strong. {emojis[3]}

{cta} 🔥

{' '.join(hashtags)}"""


def format_jargon(opener, action, justification, gratitude, future, cta, emojis, hashtags):
    """Corporate Jargon Overload: real corporate deliverables, KPIs, and alignment."""
    return f"""{opener} {emojis[0]}

Core deliverable for today's sprint:
Successfully completed: {action}.

Key Takeaways:
• Team Alignment: Kept priorities clear and streamlined our daily workflow.
• Execution: Handled critical deliverables with high focus and zero friction.
• Scalability: Built a repeatable process that sets up future success.

{justification}

{gratitude}

{future}

{cta}

{' '.join(hashtags)}"""


def format_humble_brag(opener, action, justification, gratitude, future, cta, emojis, hashtags):
    """Humble Brag: quiet modesty masking authentic, prideful celebration."""
    return f"""{opener} {emojis[0]}

I usually keep my head down and just do the work. I don't often share personal updates on here, but today felt different.

Today, I am proud to share that I accomplished:
{action}.

It might sound simple to some, but for me, this represents staying consistent, building positive daily habits, and staying grounded.

{justification}

{gratitude}

If you are working quietly toward your goals today, keep going. Small steps move mountains. 🌱

{cta}

{' '.join(hashtags)}"""


def format_inspirational_story(opener, action, justification, gratitude, future, cta, emojis, hashtags):
    """Inspirational Story: classic 3-lesson LinkedIn storytelling structure."""
    return f"""{opener} {emojis[0]}

A few years ago, I struggled with staying consistent. I often waited for the 'perfect time' before getting started.

Today was a great reminder of how much has changed:
I showed up and completed: {action}.

Here are 3 simple lessons this reminded me of:

1. Consistency beats talent every single time.
Showing up every day compounds into remarkable progress.

2. Focus on the daily habits, not just the outcome.
When you enjoy the work and respect the process, results follow naturally.

3. A supportive network is invaluable.
{gratitude}

{future} {emojis[1]}

{cta}

{' '.join(hashtags)}"""


def format_ceo(opener, action, justification, gratitude, future, cta, emojis, hashtags):
    """CEO Mode: executive leadership, sustainable growth, and daily discipline."""
    return f"""{opener} {emojis[0]}

As leaders, we often talk about high-level strategy and ambitious quarterly goals. But sustainable organizational growth always comes down to the basics: daily habits, clear priorities, and disciplined execution.

Today's executive briefing:
Successfully executed on: {action}.

Key Leadership Observations:
• Daily momentum: Consistency in the small things sets the standard for team excellence.
• Clear priorities: Eliminating distractions allows for deep, focused work.
• Sustainable pace: Taking care of fundamentals drives long-term success.

{justification}

{gratitude}

Execution is the strategy. Onward and upward! {emojis[1]}

{cta}

{' '.join(hashtags)}"""


def format_max_cringe(opener, action, justification, gratitude, future, cta, emojis, hashtags):
    """Maximum Cringe: 5 AM hustle-culture, discipline over motivation, relatable satire."""
    return f"""{opener} {emojis[0]}{emojis[1]}

Most people wait for motivation.
I rely on discipline.

Most people make excuses.
I focus on execution.

Today's checklist:
• Clear priorities: Done.
• Zero distractions: Done.
• Dominated: {action}.

Success isn't complicated. It's about showing up every single day and doing the work that others put off.

{justification}

{gratitude}

Double tap if you are committed to the grind today! Drop a '🔥' in the comments below.

{cta}

{' '.join(hashtags)}"""


MODE_FORMATTERS = {
    "Classic LinkedIn": format_classic,
    "Overenthusiastic LinkedIn": format_overenthusiastic,
    "Corporate Jargon Overload": format_jargon,
    "Humble Brag": format_humble_brag,
    "Inspirational Story": format_inspirational_story,
    "CEO Mode": format_ceo,
    "Maximum Cringe": format_max_cringe
}
