"""Generated from Smithy shape ``com.amazonaws.ec2#ReservedInstancesOfferingList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.reserved_instances_offering

ReservedInstancesOfferingList: TypeAlias = list[
    "capo_ec2.types.reserved_instances_offering.ReservedInstancesOffering"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ReservedInstancesOfferingList:
    import capo_ec2.types.reserved_instances_offering

    out: ReservedInstancesOfferingList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.reserved_instances_offering._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> ReservedInstancesOfferingList:
    import capo_ec2.types.reserved_instances_offering

    out: ReservedInstancesOfferingList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.reserved_instances_offering._deserialize_ec2_query(child)
        )
    return out
