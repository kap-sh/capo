"""Generated from Smithy shape ``com.amazonaws.ec2#IpamResourceDiscoveryAssociationState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IpamResourceDiscoveryAssociationState: TypeAlias = Literal[
    "associate-in-progress",
    "associate-complete",
    "associate-failed",
    "disassociate-in-progress",
    "disassociate-complete",
    "disassociate-failed",
    "isolate-in-progress",
    "isolate-complete",
    "restore-in-progress",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> IpamResourceDiscoveryAssociationState:
    return cast(IpamResourceDiscoveryAssociationState, text)


def _deserialize_ec2_query(el: Element) -> IpamResourceDiscoveryAssociationState:
    return _from_ec2_query_text(el.text or "")
