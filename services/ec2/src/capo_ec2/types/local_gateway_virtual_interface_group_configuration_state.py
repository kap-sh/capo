"""Generated from Smithy shape ``com.amazonaws.ec2#LocalGatewayVirtualInterfaceGroupConfigurationState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

LocalGatewayVirtualInterfaceGroupConfigurationState: TypeAlias = Literal[
    "pending",
    "incomplete",
    "available",
    "deleting",
    "deleted",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(
    text: str,
) -> LocalGatewayVirtualInterfaceGroupConfigurationState:
    return cast(LocalGatewayVirtualInterfaceGroupConfigurationState, text)


def deserialize_ec2_query(
    el: Element,
) -> LocalGatewayVirtualInterfaceGroupConfigurationState:
    return from_ec2_query_text(el.text or "")
