"""Generated from Smithy shape ``com.amazonaws.ec2#FleetOnDemandAllocationStrategy``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

FleetOnDemandAllocationStrategy: TypeAlias = Literal[
    "lowest-price",
    "prioritized",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: FleetOnDemandAllocationStrategy) -> str:
    return value


def _from_ec2_query_text(text: str) -> FleetOnDemandAllocationStrategy:
    return cast(FleetOnDemandAllocationStrategy, text)


def _serialize_ec2_query(
    value: FleetOnDemandAllocationStrategy, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> FleetOnDemandAllocationStrategy:
    return _from_ec2_query_text(el.text or "")
