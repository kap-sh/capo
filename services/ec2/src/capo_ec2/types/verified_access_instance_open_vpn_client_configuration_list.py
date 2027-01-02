"""Generated from Smithy shape ``com.amazonaws.ec2#VerifiedAccessInstanceOpenVpnClientConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.verified_access_instance_open_vpn_client_configuration

VerifiedAccessInstanceOpenVpnClientConfigurationList: TypeAlias = list[
    "capo_ec2.types.verified_access_instance_open_vpn_client_configuration.VerifiedAccessInstanceOpenVpnClientConfiguration"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> VerifiedAccessInstanceOpenVpnClientConfigurationList:
    import capo_ec2.types.verified_access_instance_open_vpn_client_configuration

    out: VerifiedAccessInstanceOpenVpnClientConfigurationList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.verified_access_instance_open_vpn_client_configuration._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> VerifiedAccessInstanceOpenVpnClientConfigurationList:
    import capo_ec2.types.verified_access_instance_open_vpn_client_configuration

    out: VerifiedAccessInstanceOpenVpnClientConfigurationList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.verified_access_instance_open_vpn_client_configuration._deserialize_ec2_query(
                child
            )
        )
    return out
