"""Generated from Smithy shape ``com.amazonaws.ec2#AllocationStrategy``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AllocationStrategy: TypeAlias = Literal[
    "lowestPrice",
    "diversified",
    "capacityOptimized",
    "capacityOptimizedPrioritized",
    "priceCapacityOptimized",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: AllocationStrategy) -> str:
    return value


def _from_ec2_query_text(text: str) -> AllocationStrategy:
    return cast(AllocationStrategy, text)


def _serialize_ec2_query(
    value: AllocationStrategy, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> AllocationStrategy:
    return _from_ec2_query_text(el.text or "")
