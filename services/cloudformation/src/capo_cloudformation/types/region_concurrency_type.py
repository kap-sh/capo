"""Generated from Smithy shape ``com.amazonaws.cloudformation#RegionConcurrencyType``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

RegionConcurrencyType: TypeAlias = Literal[
    "SEQUENTIAL",
    "PARALLEL",
]


# --- awsQuery ser/de ---
def _to_query_text(value: RegionConcurrencyType) -> str:
    return value


def _from_query_text(text: str) -> RegionConcurrencyType:
    return cast(RegionConcurrencyType, text)


def _serialize_query(
    value: RegionConcurrencyType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> RegionConcurrencyType:
    return _from_query_text(el.text or "")
