"""Generated from Smithy shape ``com.amazonaws.ec2#FleetActivityStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

FleetActivityStatus: TypeAlias = Literal[
    "error",
    "pending_fulfillment",
    "pending_termination",
    "fulfilled",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> FleetActivityStatus:
    return cast(FleetActivityStatus, text)


def _deserialize_ec2_query(el: Element) -> FleetActivityStatus:
    return _from_ec2_query_text(el.text or "")
