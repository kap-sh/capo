"""Generated from Smithy shape ``com.amazonaws.cloudsearch#SuggesterFuzzyMatching``."""

from typing import Literal, TypeAlias, cast

from capo_cloudsearch._protocol.xml import Element

SuggesterFuzzyMatching: TypeAlias = Literal[
    "none",
    "low",
    "high",
]


# --- awsQuery ser/de ---
def _to_query_text(value: SuggesterFuzzyMatching) -> str:
    return value


def _from_query_text(text: str) -> SuggesterFuzzyMatching:
    return cast(SuggesterFuzzyMatching, text)


def _serialize_query(
    value: SuggesterFuzzyMatching, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> SuggesterFuzzyMatching:
    return _from_query_text(el.text or "")
