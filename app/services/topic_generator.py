"""Small starter service for selecting conversation prompts."""

import random


TOPICS = {
    "professional": [
        "What skill has made the biggest difference in your work?",
        "What is a project you learned a lot from?",
        "What does a great team culture look like to you?",
    ],
    "party": [
        "What is a small thing that always makes your day better?",
        "If you could instantly master a hobby, what would it be?",
        "What is the most memorable trip you have taken?",
    ],
}


def generate_topic(category="party"):
    """Return one random prompt for a supported category."""
    prompts = TOPICS.get(category, TOPICS["party"])
    return random.choice(prompts)
