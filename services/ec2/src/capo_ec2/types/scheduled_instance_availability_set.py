"""Generated from Smithy shape ``com.amazonaws.ec2#ScheduledInstanceAvailabilitySet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.scheduled_instance_availability

ScheduledInstanceAvailabilitySet: TypeAlias = list[
    "capo_ec2.types.scheduled_instance_availability.ScheduledInstanceAvailability"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ScheduledInstanceAvailabilitySet:
    import capo_ec2.types.scheduled_instance_availability

    out: ScheduledInstanceAvailabilitySet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.scheduled_instance_availability._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> ScheduledInstanceAvailabilitySet:
    import capo_ec2.types.scheduled_instance_availability

    out: ScheduledInstanceAvailabilitySet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.scheduled_instance_availability._deserialize_ec2_query(child)
        )
    return out
