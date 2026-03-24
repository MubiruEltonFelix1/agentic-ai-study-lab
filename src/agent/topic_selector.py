import json
from typing import List


class TopicSelector:
    def __init__(self, llm) -> None:
        self.llm = llm

    def pick_related_topics(self, seed_topic: str, count: int = 3) -> List[str]:
        prompt = (
            "You are an AI tutor assistant.\n"
            f"Given this seed topic: '{seed_topic}', pick exactly {count} related AI study topics.\n"
            "Return only a JSON array of strings, with no extra text."
        )

        response = self.llm.invoke(prompt)
        text = getattr(response, "content", str(response)).strip()

        try:
            parsed = json.loads(text)
            if isinstance(parsed, list):
                cleaned = [str(item).strip() for item in parsed if str(item).strip()]
                return cleaned[:count]
        except json.JSONDecodeError:
            pass

        # Fallback if model does not return strict JSON.
        lines = [line.strip(" -0123456789.") for line in text.splitlines() if line.strip()]
        cleaned = [line for line in lines if line]
        return cleaned[:count] if cleaned else [
            "Machine Learning",
            "Neural Networks",
            "Natural Language Processing",
        ]
