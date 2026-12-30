from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
import re

# ---------- Exercise 1: word_count ----------
def word_count(text: str) -> dict[str, int]:
    #lower case every word
    # count all the word
    words = re.findall(r'\b\w+\b', text.lower())
    count_word = Counter(words)
    return count_word
    """Count how often each word appears. Ignore case: 'The' == 'the'."""
    ...


# ---------- Exercise 2: Conversation ----------
@dataclass
class Message:
    role: str
    content: str


@dataclass
class Conversation:
    messages: list[Message] = field(default_factory=list)

    def add(self, role: str, content: str) -> None:
        self.messages.append(Message(role, content))
    
    def last(self) -> Message | None:
        if not self.messages:
            return None
        return self.messages[-1]

# ---------- Exercise 3: top words from a file ----------
def top_words(input_path: str, output_path: str, n: int = 5) -> None:

    text = Path(input_path).read_text(encoding="utf-8").lower()
    counts = Counter(text.split())
    lines = [f"{word}: {count}" for word, count in counts.most_common(n)]
    print(lines)
    Path(output_path).write_text("\n".join(lines), encoding="utf-8")

    """Read a text file, find the n most common words, write them to output_path
    as lines like 'the: 4'."""
    ...


def main() -> None:
    # Tests for Exercise 1
    assert word_count("the cat saw the dog") == {"the": 2, "cat": 1, "saw": 1, "dog": 1}
    assert word_count("The the THE") == {"the": 3}
    assert word_count("") == {}

    # Tests for Exercise 2
    convo = Conversation()
    assert convo.last() is None
    convo.add("user", "Hi")
    convo.add("assistant", "Hello!")
    assert convo.last() == Message("assistant", "Hello!")
    assert len(convo.messages) == 2

    # Test for Exercise 3
    Path("sample.txt").write_text("a b a c a b d e a b", encoding="utf-8")
    top_words("sample.txt", "report.txt", n=3)
    assert Path("report.txt").read_text(encoding="utf-8").splitlines() == ["a: 4", "b: 3", "c: 1"]

    print("All Day 2 tests passed")


if __name__ == "__main__":
    main()