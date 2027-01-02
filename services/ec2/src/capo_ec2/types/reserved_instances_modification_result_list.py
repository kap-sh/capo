"""Generated from Smithy shape ``com.amazonaws.ec2#ReservedInstancesModificationResultList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.reserved_instances_modification_result

ReservedInstancesModificationResultList: TypeAlias = list[
    "capo_ec2.types.reserved_instances_modification_result.ReservedInstancesModificationResult"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ReservedInstancesModificationResultList:
    import capo_ec2.types.reserved_instances_modification_result

    out: ReservedInstancesModificationResultList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.reserved_instances_modification_result._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> ReservedInstancesModificationResultList:
    import capo_ec2.types.reserved_instances_modification_result

    out: ReservedInstancesModificationResultList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.reserved_instances_modification_result._deserialize_ec2_query(
                child
            )
        )
    return out
