"""Generated from Smithy shape ``com.amazonaws.ec2#NatGatewayApplianceType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

NatGatewayApplianceType: TypeAlias = Literal["network-firewall-proxy",]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> NatGatewayApplianceType:
    return cast(NatGatewayApplianceType, text)


def _deserialize_ec2_query(el: Element) -> NatGatewayApplianceType:
    return _from_ec2_query_text(el.text or "")
