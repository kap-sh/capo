"""Generated from Smithy shape ``com.amazonaws.ec2#AutoProvisionZonesState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AutoProvisionZonesState: TypeAlias = Literal[
    "enabled",
    "disabled",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> AutoProvisionZonesState:
    return cast(AutoProvisionZonesState, text)


def _deserialize_ec2_query(el: Element) -> AutoProvisionZonesState:
    return _from_ec2_query_text(el.text or "")
