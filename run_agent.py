from src.agent.orchestrator import AIAgentStudyOrchestrator


def main() -> None:
    seed_topic = "Artificial Intelligence"

    print("=" * 72)
    print("AI AGENT STUDY ASSISTANT")
    print("=" * 72)
    print(f"Seed topic: {seed_topic}")

    orchestrator = AIAgentStudyOrchestrator()
    orchestrator.run(seed_topic)


if __name__ == "__main__":
    main()
