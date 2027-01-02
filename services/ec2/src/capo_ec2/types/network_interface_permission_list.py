"""Generated from Smithy shape ``com.amazonaws.ec2#NetworkInterfacePermissionList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.network_interface_permission

NetworkInterfacePermissionList: TypeAlias = list[
    "capo_ec2.types.network_interface_permission.NetworkInterfacePermission"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> NetworkInterfacePermissionList:
    import capo_ec2.types.network_interface_permission

    out: NetworkInterfacePermissionList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.network_interface_permission._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> NetworkInterfacePermissionList:
    import capo_ec2.types.network_interface_permission

    out: NetworkInterfacePermissionList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.network_interface_permission._deserialize_ec2_query(child)
        )
    return out
