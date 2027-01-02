"""Generated from Smithy shape ``com.amazonaws.autoscaling#CapacityDistributionStrategy``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

CapacityDistributionStrategy: TypeAlias = Literal[
    "balanced-only",
    "balanced-best-effort",
    "reservations-then-balanced",
]


# --- awsQuery ser/de ---
def _to_query_text(value: CapacityDistributionStrategy) -> str:
    return value


def _from_query_text(text: str) -> CapacityDistributionStrategy:
    return cast(CapacityDistributionStrategy, text)


def _serialize_query(
    value: CapacityDistributionStrategy, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> CapacityDistributionStrategy:
    return _from_query_text(el.text or "")
