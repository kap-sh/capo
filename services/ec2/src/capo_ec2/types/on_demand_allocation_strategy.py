"""Generated from Smithy shape ``com.amazonaws.ec2#OnDemandAllocationStrategy``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

OnDemandAllocationStrategy: TypeAlias = Literal[
    "lowestPrice",
    "prioritized",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: OnDemandAllocationStrategy) -> str:
    return value


def _from_ec2_query_text(text: str) -> OnDemandAllocationStrategy:
    return cast(OnDemandAllocationStrategy, text)


def _serialize_ec2_query(
    value: OnDemandAllocationStrategy, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> OnDemandAllocationStrategy:
    return _from_ec2_query_text(el.text or "")
