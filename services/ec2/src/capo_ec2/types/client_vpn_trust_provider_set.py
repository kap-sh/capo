"""Generated from Smithy shape ``com.amazonaws.ec2#ClientVpnTrustProviderSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.client_vpn_trust_provider

ClientVpnTrustProviderSet: TypeAlias = list[
    "capo_ec2.types.client_vpn_trust_provider.ClientVpnTrustProvider"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ClientVpnTrustProviderSet:
    import capo_ec2.types.client_vpn_trust_provider

    out: ClientVpnTrustProviderSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.client_vpn_trust_provider._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> ClientVpnTrustProviderSet:
    import capo_ec2.types.client_vpn_trust_provider

    out: ClientVpnTrustProviderSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.client_vpn_trust_provider._deserialize_ec2_query(child)
        )
    return out
