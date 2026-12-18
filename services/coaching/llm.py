import os
from services.config.workout_config import PROMPT


class LLMCoach:
    def __init__(self, groq_client, model=None):
        self.client = groq_client
        self.history = []
        self.system_prompt = PROMPT
        self.model = model or os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

    def give_feedback(self, event, issue):
        prompt = f"Event: {event}"

        if issue:
            prompt += f" Form Issue: {issue}"

        messages = [
            {"role": "system", "content": self.system_prompt},
            *self.history[-10:],
            {"role": "user", "content": prompt},
        ]

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.4,
            )
            text = response.choices[0].message.content.strip()
        except Exception as e:
            print(f"[LLMCoach Error] {e}")
            return f"Keep going! Focus on your form." if not issue else f"Watch your form: {issue}."

        self.history.append({"role": "user", "content": prompt})
        self.history.append({"role": "assistant", "content": text})

        return text