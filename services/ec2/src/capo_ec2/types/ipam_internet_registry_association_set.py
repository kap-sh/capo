"""Generated from Smithy shape ``com.amazonaws.ec2#IpamInternetRegistryAssociationSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_internet_registry_association

IpamInternetRegistryAssociationSet: TypeAlias = list[
    "capo_ec2.types.ipam_internet_registry_association.IpamInternetRegistryAssociation"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> IpamInternetRegistryAssociationSet:
    import capo_ec2.types.ipam_internet_registry_association

    out: IpamInternetRegistryAssociationSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.ipam_internet_registry_association._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> IpamInternetRegistryAssociationSet:
    import capo_ec2.types.ipam_internet_registry_association

    out: IpamInternetRegistryAssociationSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.ipam_internet_registry_association._deserialize_ec2_query(
                child
            )
        )
    return out
