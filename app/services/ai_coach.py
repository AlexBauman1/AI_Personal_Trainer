import random

class AICoach:
    def suggest_motivation(self):
        messages = [
            "Keep pushing, you're stronger than you think!",
            "Consistency is the key to success.",
            "Every rep takes you closer to your goal!"
        ]
        return random.choice(messages)
