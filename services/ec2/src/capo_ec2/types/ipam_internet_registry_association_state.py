"""Generated from Smithy shape ``com.amazonaws.ec2#IpamInternetRegistryAssociationState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

"""<p>The state of an IPAM internet registry association.</p>"""
IpamInternetRegistryAssociationState: TypeAlias = Literal[
    "pending-enable",
    "create-in-progress",
    "create-failed",
    "enable-in-progress",
    "enable-complete",
    "enable-failed",
    "disable-in-progress",
    "disable-complete",
    "disable-failed",
    "delete-in-progress",
    "delete-complete",
    "delete-failed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> IpamInternetRegistryAssociationState:
    return cast(IpamInternetRegistryAssociationState, text)


def _deserialize_ec2_query(el: Element) -> IpamInternetRegistryAssociationState:
    return _from_ec2_query_text(el.text or "")
