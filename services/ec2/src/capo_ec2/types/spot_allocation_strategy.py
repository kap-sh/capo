"""Generated from Smithy shape ``com.amazonaws.ec2#SpotAllocationStrategy``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SpotAllocationStrategy: TypeAlias = Literal[
    "lowest-price",
    "diversified",
    "capacity-optimized",
    "capacity-optimized-prioritized",
    "price-capacity-optimized",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: SpotAllocationStrategy) -> str:
    return value


def _from_ec2_query_text(text: str) -> SpotAllocationStrategy:
    return cast(SpotAllocationStrategy, text)


def _serialize_ec2_query(
    value: SpotAllocationStrategy, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> SpotAllocationStrategy:
    return _from_ec2_query_text(el.text or "")
