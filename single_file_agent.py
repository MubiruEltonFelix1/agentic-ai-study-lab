import json
import os
from typing import Dict, List, Optional

import wikipedia
from dotenv import load_dotenv

try:
    from langchain_openai import ChatOpenAI
except ImportError:
    from langchain.chat_models import ChatOpenAI


def print_step(step_number: int, title: str) -> None:
    print("\n" + "-" * 72)
    print(f"STEP {step_number}: {title}")
    print("-" * 72)


def get_wikipedia_summary(topic: str, sentences: int = 4) -> str:
    try:
        return wikipedia.summary(topic, sentences=sentences, auto_suggest=True)
    except wikipedia.DisambiguationError as exc:
        first_option: Optional[str] = exc.options[0] if exc.options else None
        if first_option:
            return wikipedia.summary(first_option, sentences=sentences)
        return f"Could not resolve a unique Wikipedia page for '{topic}'."
    except wikipedia.PageError:
        return f"No Wikipedia page found for '{topic}'."
    except Exception as exc:  # noqa: BLE001
        return f"Wikipedia lookup failed for '{topic}': {exc}"


def pick_related_topics(llm, seed_topic: str, count: int = 3) -> List[str]:
    prompt = (
        "You are an AI tutor assistant.\n"
        f"Given this seed topic: '{seed_topic}', pick exactly {count} related AI study topics.\n"
        "Return only a JSON array of strings, with no extra text."
    )
    response = llm.invoke(prompt)
    text = getattr(response, "content", str(response)).strip()

    try:
        parsed = json.loads(text)
        if isinstance(parsed, list):
            cleaned = [str(item).strip() for item in parsed if str(item).strip()]
            return cleaned[:count]
    except json.JSONDecodeError:
        pass

    lines = [line.strip(" -0123456789.") for line in text.splitlines() if line.strip()]
    cleaned = [line for line in lines if line]
    return cleaned[:count] if cleaned else [
        "Machine Learning",
        "Neural Networks",
        "Natural Language Processing",
    ]


def summarize_to_bullets(llm, topic: str, source_summary: str) -> List[str]:
    prompt = (
        "You are an AI study coach.\n"
        f"Topic: {topic}\n"
        "Based on the source text below, create 2 to 3 concise bullet points for beginners.\n"
        "Bullet format: start each line with '- '.\n"
        f"Source text:\n{source_summary}\n"
    )

    response = llm.invoke(prompt)
    text = getattr(response, "content", str(response)).strip()
    bullets = [line.strip() for line in text.splitlines() if line.strip().startswith("- ")]

    if bullets:
        return bullets[:3]

    return [
        f"- {topic} is a core AI concept that supports practical applications.",
        f"- Understanding {topic} helps you connect theory to real systems.",
    ]


def build_learning_path(llm, topic_bullets: Dict[str, List[str]]) -> str:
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

    response = llm.invoke(prompt)
    return getattr(response, "content", str(response)).strip()


def run_agent(seed_topic: str = "Artificial Intelligence") -> None:
    load_dotenv()

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise EnvironmentError(
            "OPENAI_API_KEY not found. Create a .env file from .env.example first."
        )

    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    llm = ChatOpenAI(model=model, temperature=0.3)
    memory_entries: List[str] = []

    print("=" * 72)
    print("AI AGENT STUDY ASSISTANT (SINGLE FILE)")
    print("=" * 72)
    print(f"Seed topic: {seed_topic}")

    print_step(1, "Agent planning and reasoning")
    thinking_prompt = (
        "In 2 short lines, describe your high-level plan for studying this topic and"
        f" related areas: {seed_topic}."
    )
    thinking_response = llm.invoke(thinking_prompt)
    thinking_note = getattr(thinking_response, "content", str(thinking_response)).strip()
    print(thinking_note)
    memory_entries.append(f"User: Seed topic: {seed_topic}")
    memory_entries.append(f"Agent: {thinking_note}")

    print_step(2, "Selecting 3 related AI topics")
    related_topics = pick_related_topics(llm, seed_topic, count=3)
    print(", ".join(related_topics))
    memory_entries.append("User: Selected related topics")
    memory_entries.append(f"Agent: {', '.join(related_topics)}")

    print_step(3, "Retrieving Wikipedia summaries")
    topic_to_source: Dict[str, str] = {}
    for topic in related_topics:
        summary = get_wikipedia_summary(topic)
        topic_to_source[topic] = summary
        preview = summary[:220].replace("\n", " ")
        print(f"{topic}: {preview}{'...' if len(summary) > 220 else ''}")
        memory_entries.append(f"User: Wikipedia lookup for {topic}")
        memory_entries.append(f"Agent: {preview}")

    print_step(4, "Summarizing each topic into 2-3 bullets")
    topic_bullets: Dict[str, List[str]] = {}
    for topic in related_topics:
        bullets = summarize_to_bullets(llm, topic, topic_to_source[topic])
        topic_bullets[topic] = bullets

        print(f"\n{topic}")
        for bullet in bullets:
            print(bullet)

        memory_entries.append(f"User: Bullets for {topic}")
        memory_entries.append(f"Agent: {' | '.join(bullets)}")

    print_step(5, "Building recommended learning path")
    learning_path = build_learning_path(llm, topic_bullets)
    print(learning_path)
    memory_entries.append("User: Recommended learning path")
    memory_entries.append(f"Agent: {learning_path}")

    print_step(6, "Memory snapshot (multi-step context)")
    print("\n".join(memory_entries) if memory_entries else "Memory is currently empty.")


if __name__ == "__main__":
    run_agent()
