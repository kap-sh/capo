"""Generated from Smithy shape ``com.amazonaws.ec2#VpnTunnelProvisioningStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VpnTunnelProvisioningStatus: TypeAlias = Literal[
    "available",
    "pending",
    "failed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> VpnTunnelProvisioningStatus:
    return cast(VpnTunnelProvisioningStatus, text)


def _deserialize_ec2_query(el: Element) -> VpnTunnelProvisioningStatus:
    return _from_ec2_query_text(el.text or "")
