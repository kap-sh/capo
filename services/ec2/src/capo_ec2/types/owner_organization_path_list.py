"""Generated from Smithy shape ``com.amazonaws.ec2#OwnerOrganizationPathList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.owner_organization_path

OwnerOrganizationPathList: TypeAlias = list[
    "capo_ec2.types.owner_organization_path.OwnerOrganizationPath"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> OwnerOrganizationPathList:
    import capo_ec2.types.owner_organization_path

    out: OwnerOrganizationPathList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.owner_organization_path._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> OwnerOrganizationPathList:
    import capo_ec2.types.owner_organization_path

    out: OwnerOrganizationPathList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.owner_organization_path._deserialize_ec2_query(child))
    return out
