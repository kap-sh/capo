"""Generated from Smithy shape ``com.amazonaws.ec2#AssociatedRolesList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.associated_role

AssociatedRolesList: TypeAlias = list["capo_ec2.types.associated_role.AssociatedRole"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AssociatedRolesList:
    import capo_ec2.types.associated_role

    out: AssociatedRolesList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.associated_role._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> AssociatedRolesList:
    import capo_ec2.types.associated_role

    out: AssociatedRolesList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.associated_role._deserialize_ec2_query(child))
    return out
