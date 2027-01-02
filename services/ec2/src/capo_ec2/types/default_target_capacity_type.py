"""Generated from Smithy shape ``com.amazonaws.ec2#DefaultTargetCapacityType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

DefaultTargetCapacityType: TypeAlias = Literal[
    "spot",
    "on-demand",
    "capacity-block",
    "reserved-capacity",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: DefaultTargetCapacityType) -> str:
    return value


def _from_ec2_query_text(text: str) -> DefaultTargetCapacityType:
    return cast(DefaultTargetCapacityType, text)


def _serialize_ec2_query(
    value: DefaultTargetCapacityType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> DefaultTargetCapacityType:
    return _from_ec2_query_text(el.text or "")
