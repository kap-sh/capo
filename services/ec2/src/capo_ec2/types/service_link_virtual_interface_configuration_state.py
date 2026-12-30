"""Generated from Smithy shape ``com.amazonaws.ec2#ServiceLinkVirtualInterfaceConfigurationState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ServiceLinkVirtualInterfaceConfigurationState: TypeAlias = Literal[
    "pending",
    "available",
    "deleting",
    "deleted",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> ServiceLinkVirtualInterfaceConfigurationState:
    return cast(ServiceLinkVirtualInterfaceConfigurationState, text)


def deserialize_ec2_query(el: Element) -> ServiceLinkVirtualInterfaceConfigurationState:
    return from_ec2_query_text(el.text or "")
