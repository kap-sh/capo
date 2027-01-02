"""Generated from Smithy shape ``com.amazonaws.ec2#ClientVpnAuthenticationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.client_vpn_authentication

ClientVpnAuthenticationList: TypeAlias = list[
    "capo_ec2.types.client_vpn_authentication.ClientVpnAuthentication"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ClientVpnAuthenticationList:
    import capo_ec2.types.client_vpn_authentication

    out: ClientVpnAuthenticationList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.client_vpn_authentication._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> ClientVpnAuthenticationList:
    import capo_ec2.types.client_vpn_authentication

    out: ClientVpnAuthenticationList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.client_vpn_authentication._deserialize_ec2_query(child)
        )
    return out
