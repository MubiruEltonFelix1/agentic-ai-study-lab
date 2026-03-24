from typing import Optional
import wikipedia


class WikipediaSearchTool:
    def __init__(self, sentences: int = 4) -> None:
        self.sentences = sentences

    def get_summary(self, topic: str) -> str:
        try:
            return wikipedia.summary(topic, sentences=self.sentences, auto_suggest=True)
        except wikipedia.DisambiguationError as exc:
            # Use the first candidate when the topic is ambiguous.
            first_option: Optional[str] = exc.options[0] if exc.options else None
            if first_option:
                return wikipedia.summary(first_option, sentences=self.sentences)
            return f"Could not resolve a unique Wikipedia page for '{topic}'."
        except wikipedia.PageError:
            return f"No Wikipedia page found for '{topic}'."
        except Exception as exc:  # noqa: BLE001
            return f"Wikipedia lookup failed for '{topic}': {exc}"
