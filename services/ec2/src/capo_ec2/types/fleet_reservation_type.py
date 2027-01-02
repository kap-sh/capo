"""Generated from Smithy shape ``com.amazonaws.ec2#FleetReservationType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

FleetReservationType: TypeAlias = Literal[
    "on-demand-capacity-reservation",
    "capacity-block",
    "interruptible-capacity-reservation",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: FleetReservationType) -> str:
    return value


def _from_ec2_query_text(text: str) -> FleetReservationType:
    return cast(FleetReservationType, text)


def _serialize_ec2_query(
    value: FleetReservationType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> FleetReservationType:
    return _from_ec2_query_text(el.text or "")
