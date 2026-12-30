"""Generated from Smithy shape ``com.amazonaws.ec2#VpnProtocol``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VpnProtocol: TypeAlias = Literal["openvpn",]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> VpnProtocol:
    return cast(VpnProtocol, text)


def deserialize_ec2_query(el: Element) -> VpnProtocol:
    return from_ec2_query_text(el.text or "")
