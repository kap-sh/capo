"""Generated from Smithy shape ``com.amazonaws.autoscaling#BurstablePerformance``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

BurstablePerformance: TypeAlias = Literal[
    "included",
    "excluded",
    "required",
]


# --- awsQuery ser/de ---
def _to_query_text(value: BurstablePerformance) -> str:
    return value


def _from_query_text(text: str) -> BurstablePerformance:
    return cast(BurstablePerformance, text)


def _serialize_query(
    value: BurstablePerformance, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> BurstablePerformance:
    return _from_query_text(el.text or "")
