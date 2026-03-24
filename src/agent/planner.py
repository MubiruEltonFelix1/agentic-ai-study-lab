from typing import Dict, List


class LearningPathPlanner:
    def __init__(self, llm) -> None:
        self.llm = llm

    def build_learning_path(self, topic_bullets: Dict[str, List[str]]) -> str:
        formatted = []
        for topic, bullets in topic_bullets.items():
            formatted.append(topic)
            formatted.extend(bullets)
            formatted.append("")

        prompt = (
            "Create a practical learning path for a student based on these AI topics and notes.\n"
            "Requirements:\n"
            "1) Use a numbered sequence.\n"
            "2) Include what to study first, second, third.\n"
            "3) Add a mini project idea at the end.\n"
            "Keep it concise and actionable.\n\n"
            + "\n".join(formatted)
        )

        response = self.llm.invoke(prompt)
        return getattr(response, "content", str(response)).strip()
