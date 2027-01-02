"""Generated from Smithy shape ``com.amazonaws.rds#AvailableCapacityPerAvailabilityZoneList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.available_capacity_per_availability_zone

AvailableCapacityPerAvailabilityZoneList: TypeAlias = list[
    "capo_rds.types.available_capacity_per_availability_zone.AvailableCapacityPerAvailabilityZone"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AvailableCapacityPerAvailabilityZoneList:
    import capo_rds.types.available_capacity_per_availability_zone

    out: AvailableCapacityPerAvailabilityZoneList = []
    for child in el.findall("AvailableCapacityPerAvailabilityZone"):
        out.append(
            capo_rds.types.available_capacity_per_availability_zone._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> AvailableCapacityPerAvailabilityZoneList:
    import capo_rds.types.available_capacity_per_availability_zone

    out: AvailableCapacityPerAvailabilityZoneList = []
    for child in parent.findall(tag):
        out.append(
            capo_rds.types.available_capacity_per_availability_zone._deserialize_query(
                child
            )
        )
    return out
