"""Generated from Smithy shape ``com.amazonaws.neptune#AvailabilityZoneList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.availability_zone

AvailabilityZoneList: TypeAlias = list[
    "capo_neptune.types.availability_zone.AvailabilityZone"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> AvailabilityZoneList:
    import capo_neptune.types.availability_zone

    out: AvailabilityZoneList = []
    for child in el.findall("AvailabilityZone"):
        out.append(capo_neptune.types.availability_zone.deserialize_query(child))
    return out


def deserialize_query_flat(parent: Element, tag: str) -> AvailabilityZoneList:
    import capo_neptune.types.availability_zone

    out: AvailabilityZoneList = []
    for child in parent.findall(tag):
        out.append(capo_neptune.types.availability_zone.deserialize_query(child))
    return out
