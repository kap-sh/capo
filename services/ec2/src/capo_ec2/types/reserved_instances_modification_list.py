"""Generated from Smithy shape ``com.amazonaws.ec2#ReservedInstancesModificationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.reserved_instances_modification

ReservedInstancesModificationList: TypeAlias = list[
    "capo_ec2.types.reserved_instances_modification.ReservedInstancesModification"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ReservedInstancesModificationList:
    import capo_ec2.types.reserved_instances_modification

    out: ReservedInstancesModificationList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.reserved_instances_modification._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> ReservedInstancesModificationList:
    import capo_ec2.types.reserved_instances_modification

    out: ReservedInstancesModificationList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.reserved_instances_modification._deserialize_ec2_query(child)
        )
    return out
