"""Generated from Smithy shape ``com.amazonaws.ec2#FleetType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

FleetType: TypeAlias = Literal[
    "request",
    "maintain",
    "instant",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: FleetType) -> str:
    return value


def _from_ec2_query_text(text: str) -> FleetType:
    return cast(FleetType, text)


def _serialize_ec2_query(
    value: FleetType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> FleetType:
    return _from_ec2_query_text(el.text or "")
