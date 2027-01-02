"""Generated from Smithy shape ``com.amazonaws.ec2#VerifiedAccessInstanceOpenVpnClientConfigurationRouteList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.verified_access_instance_open_vpn_client_configuration_route

VerifiedAccessInstanceOpenVpnClientConfigurationRouteList: TypeAlias = list[
    "capo_ec2.types.verified_access_instance_open_vpn_client_configuration_route.VerifiedAccessInstanceOpenVpnClientConfigurationRoute"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> VerifiedAccessInstanceOpenVpnClientConfigurationRouteList:
    import capo_ec2.types.verified_access_instance_open_vpn_client_configuration_route

    out: VerifiedAccessInstanceOpenVpnClientConfigurationRouteList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.verified_access_instance_open_vpn_client_configuration_route._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> VerifiedAccessInstanceOpenVpnClientConfigurationRouteList:
    import capo_ec2.types.verified_access_instance_open_vpn_client_configuration_route

    out: VerifiedAccessInstanceOpenVpnClientConfigurationRouteList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.verified_access_instance_open_vpn_client_configuration_route._deserialize_ec2_query(
                child
            )
        )
    return out
