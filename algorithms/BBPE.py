from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, List, Tuple, Iterable, Optional
from collections import Counter
import json


Pair = Tuple[int, int]


def bytes_to_ids(text: str) -> List[int]:
    # UTF-8 bytes => base tokens [0..255]
    return list(text.encode("utf-8"))


def ids_to_text(byte_ids: List[int]) -> str:
    # Base tokens => bytes => UTF-8 (replace invalid sequences)
    return bytes(byte_ids).decode("utf-8", errors="replace")


def get_pair_counts(seqs: Iterable[List[int]]) -> Counter[Pair]:
    c = Counter()
    for s in seqs:
        for i in range(len(s) - 1):
            c[(s[i], s[i + 1])] += 1
    return c


def merge_pair_in_sequence(seq: List[int], pair: Pair, new_id: int) -> List[int]:
    # Replace occurrences of (a,b) with new_id (greedy, left-to-right)
    a, b = pair
    out = []
    i = 0
    while i < len(seq):
        if i + 1 < len(seq) and seq[i] == a and seq[i + 1] == b:
            out.append(new_id)
            i += 2
        else:
            out.append(seq[i])
            i += 1
    return out


@dataclass
class BBPETokenizer:
    """
    Educational Byte-level BPE tokenizer.
    - Base vocab: 0..255 are raw bytes
    - New tokens: 256, 257, ... are merges
    - merges: ordered list of merges applied during encoding
    """
    merges: List[Pair]
    vocab_size: int

    def __post_init__(self):
        # Rank map: pair -> priority (lower = earlier merge)
        self.pair_rank: Dict[Pair, int] = {p: i for i, p in enumerate(self.merges)}

    @property
    def base_vocab_size(self) -> int:
        return 256

    def train(self,
              texts: List[str],
              vocab_size: int = 1000,
              min_pair_freq: int = 2,
              max_merges: Optional[int] = None) -> "BBPETokenizer":
        """
        Train BPE merges on UTF-8 bytes.
        - vocab_size includes base 256 + merges
        - min_pair_freq stops if best pair is too rare
        """
        if vocab_size < self.base_vocab_size:
            raise ValueError("vocab_size must be >= 256")

        seqs = [bytes_to_ids(t) for t in texts]
        merges: List[Pair] = []

        target_merges = vocab_size - self.base_vocab_size
        if max_merges is not None:
            target_merges = min(target_merges, max_merges)

        next_id = self.base_vocab_size

        for _ in range(target_merges):
            pair_counts = get_pair_counts(seqs)
            if not pair_counts:
                break

            (best_pair, best_freq) = pair_counts.most_common(1)[0]
            if best_freq < min_pair_freq:
                break

            merges.append(best_pair)

            # Apply merge to all sequences
            seqs = [merge_pair_in_sequence(s, best_pair, next_id) for s in seqs]
            next_id += 1

        self.merges = merges
        self.vocab_size = self.base_vocab_size + len(merges)
        self.pair_rank = {p: i for i, p in enumerate(self.merges)}
        return self

    def encode(self, text: str) -> List[int]:
        """
        Encode by repeatedly merging the best-ranked pair available.
        This is a simple (readable) implementation.
        """
        tokens = bytes_to_ids(text)

        # Repeatedly apply merges in rank order by scanning pairs
        # Stop when no mergeable pairs exist.
        while True:
            if len(tokens) < 2:
                break

            # Find best pair in current tokens (lowest rank)
            best_i = None
            best_rank = None
            for i in range(len(tokens) - 1):
                pair = (tokens[i], tokens[i + 1])
                r = self.pair_rank.get(pair)
                if r is None:
                    continue
                if best_rank is None or r < best_rank:
                    best_rank = r
                    best_i = i

            if best_i is None:
                break

            pair = (tokens[best_i], tokens[best_i + 1])
            new_id = self.base_vocab_size + self.pair_rank[pair]

            # Merge only at the chosen location, then continue
            tokens = tokens[:best_i] + [new_id] + tokens[best_i + 2:]

        return tokens

    def decode(self, token_ids: List[int]) -> str:
        """
        Decode tokens back to bytes then UTF-8 string.
        We expand merged tokens back into byte sequences.
        """
        # Build expansions for merged tokens
        # token_id = 256 + merge_index corresponds to merges[merge_index]
        expansions: Dict[int, List[int]] = {i: [i] for i in range(self.base_vocab_size)}

        for idx, (a, b) in enumerate(self.merges):
            tok = self.base_vocab_size + idx
            expansions[tok] = expansions[a] + expansions[b]

        byte_ids: List[int] = []
        for t in token_ids:
            if t not in expansions:
                raise ValueError(f"Unknown token id: {t}")
            byte_ids.extend(expansions[t])

        return ids_to_text(byte_ids)

    def save(self, path: str) -> None:
        data = {
            "vocab_size": self.vocab_size,
            "merges": self.merges,
        }
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f)

    @classmethod
    def load(cls, path: str) -> "BBPETokenizer":
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        merges = [tuple(m) for m in data["merges"]]
        return cls(merges=merges, vocab_size=data["vocab_size"])


if __name__ == "__main__":
    # Demo
    texts = [
        "hello hello",
        "hello world",
        "low low lower",
        "你好世界 hello",
    ]

    tok = BBPETokenizer(merges=[], vocab_size=256).train(texts, vocab_size=300, min_pair_freq=2)
    s = "hello world 你好"
    ids = tok.encode(s)
    s2 = tok.decode(ids)

    print("merges learned:", len(tok.merges))
    print("encoded:", ids[:50], "...")
    print("decoded:", s2)
