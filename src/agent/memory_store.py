from typing import List


class AgentMemoryStore:
    def __init__(self) -> None:
        self._entries: List[str] = []

    def remember(self, user_input: str, agent_output: str) -> None:
        self._entries.append(f"User: {user_input}")
        self._entries.append(f"Agent: {agent_output}")

    def dump(self) -> str:
        return "\n".join(self._entries)
