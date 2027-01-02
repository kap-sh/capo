"""Generated from Smithy shape ``com.amazonaws.ec2#IpamAssociatedResourceDiscoveryStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IpamAssociatedResourceDiscoveryStatus: TypeAlias = Literal[
    "active",
    "not-found",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> IpamAssociatedResourceDiscoveryStatus:
    return cast(IpamAssociatedResourceDiscoveryStatus, text)


def _deserialize_ec2_query(el: Element) -> IpamAssociatedResourceDiscoveryStatus:
    return _from_ec2_query_text(el.text or "")
