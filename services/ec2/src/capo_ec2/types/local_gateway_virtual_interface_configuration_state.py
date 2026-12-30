"""Generated from Smithy shape ``com.amazonaws.ec2#LocalGatewayVirtualInterfaceConfigurationState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

LocalGatewayVirtualInterfaceConfigurationState: TypeAlias = Literal[
    "pending",
    "available",
    "deleting",
    "deleted",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> LocalGatewayVirtualInterfaceConfigurationState:
    return cast(LocalGatewayVirtualInterfaceConfigurationState, text)


def deserialize_ec2_query(
    el: Element,
) -> LocalGatewayVirtualInterfaceConfigurationState:
    return from_ec2_query_text(el.text or "")
