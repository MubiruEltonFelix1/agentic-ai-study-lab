from typing import List


class TopicSummarizer:
    def __init__(self, llm) -> None:
        self.llm = llm

    def summarize_to_bullets(self, topic: str, source_summary: str) -> List[str]:
        prompt = (
            "You are an AI study coach.\n"
            f"Topic: {topic}\n"
            "Based on the source text below, create 2 to 3 concise bullet points for beginners.\n"
            "Bullet format: start each line with '- '.\n"
            f"Source text:\n{source_summary}\n"
        )

        response = self.llm.invoke(prompt)
        text = getattr(response, "content", str(response)).strip()

        bullets = []
        for line in text.splitlines():
            line = line.strip()
            if line.startswith("- "):
                bullets.append(line)

        if bullets:
            return bullets[:3]

        # Fallback to deterministic bullets if formatting fails.
        fallback = [
            f"- {topic} is a core AI concept that supports practical applications.",
            f"- Understanding {topic} helps you connect theory to real systems.",
        ]
        return fallback
