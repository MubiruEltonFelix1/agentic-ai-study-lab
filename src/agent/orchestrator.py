from typing import Dict, List

try:
    from langchain_openai import ChatOpenAI
except ImportError:
    # Compatibility fallback for older LangChain setups.
    from langchain.chat_models import ChatOpenAI

from src.agent.memory_store import AgentMemoryStore
from src.agent.planner import LearningPathPlanner
from src.agent.summarizer import TopicSummarizer
from src.agent.topic_selector import TopicSelector
from src.config import OPENAI_MODEL, TEMPERATURE, validate_environment
from src.tools.wikipedia_tool import WikipediaSearchTool
from src.utils.console import print_detail, print_step


class AIAgentStudyOrchestrator:
    def __init__(self) -> None:
        validate_environment()
        self.llm = ChatOpenAI(model=OPENAI_MODEL, temperature=TEMPERATURE)

        self.memory = AgentMemoryStore()
        self.topic_selector = TopicSelector(self.llm)
        self.wikipedia_tool = WikipediaSearchTool(sentences=4)
        self.summarizer = TopicSummarizer(self.llm)
        self.planner = LearningPathPlanner(self.llm)

    def _get_thinking_note(self, seed_topic: str) -> str:
        prompt = (
            "In 2 short lines, describe your high-level plan for studying this topic and"
            f" related areas: {seed_topic}."
        )
        response = self.llm.invoke(prompt)
        return getattr(response, "content", str(response)).strip()

    def run(self, seed_topic: str) -> None:
        print_step(1, "Agent planning and reasoning")
        thinking_note = self._get_thinking_note(seed_topic)
        print_detail("Agent thinking", thinking_note)
        self.memory.remember(f"Seed topic: {seed_topic}", thinking_note)

        print_step(2, "Selecting 3 related AI topics")
        related_topics = self.topic_selector.pick_related_topics(seed_topic, count=3)
        print_detail("Chosen topics", ", ".join(related_topics))
        self.memory.remember("Selected related topics", ", ".join(related_topics))

        print_step(3, "Retrieving Wikipedia summaries")
        topic_to_source: Dict[str, str] = {}
        for topic in related_topics:
            summary = self.wikipedia_tool.get_summary(topic)
            topic_to_source[topic] = summary
            preview = summary[:220].replace("\n", " ")
            print_detail(f"Wikipedia ({topic})", preview + ("..." if len(summary) > 220 else ""))
            self.memory.remember(f"Wikipedia lookup for {topic}", preview)

        print_step(4, "Summarizing each topic into 2-3 bullets")
        topic_bullets: Dict[str, List[str]] = {}
        for topic in related_topics:
            bullets = self.summarizer.summarize_to_bullets(topic, topic_to_source[topic])
            topic_bullets[topic] = bullets

            print(f"\n{topic}")
            for bullet in bullets:
                print(bullet)

            self.memory.remember(f"Bullets for {topic}", " | ".join(bullets))

        print_step(5, "Building recommended learning path")
        learning_path = self.planner.build_learning_path(topic_bullets)
        print(learning_path)
        self.memory.remember("Recommended learning path", learning_path)

        print_step(6, "Memory snapshot (multi-step context)")
        memory_snapshot = self.memory.dump()
        print(memory_snapshot if memory_snapshot else "Memory is currently empty.")
