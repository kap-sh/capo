"""Generated from Smithy shape ``com.amazonaws.cloudsearch#AlgorithmicStemming``."""

from typing import Literal, TypeAlias, cast

from capo_cloudsearch._protocol.xml import Element

AlgorithmicStemming: TypeAlias = Literal[
    "none",
    "minimal",
    "light",
    "full",
]


# --- awsQuery ser/de ---
def _to_query_text(value: AlgorithmicStemming) -> str:
    return value


def _from_query_text(text: str) -> AlgorithmicStemming:
    return cast(AlgorithmicStemming, text)


def _serialize_query(
    value: AlgorithmicStemming, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> AlgorithmicStemming:
    return _from_query_text(el.text or "")
