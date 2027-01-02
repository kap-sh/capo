"""Generated from Smithy shape ``com.amazonaws.redshift#AvailabilityZoneList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.availability_zone

AvailabilityZoneList: TypeAlias = list[
    "capo_redshift.types.availability_zone.AvailabilityZone"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AvailabilityZoneList:
    import capo_redshift.types.availability_zone

    out: AvailabilityZoneList = []
    for child in el.findall("AvailabilityZone"):
        out.append(capo_redshift.types.availability_zone._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> AvailabilityZoneList:
    import capo_redshift.types.availability_zone

    out: AvailabilityZoneList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.availability_zone._deserialize_query(child))
    return out
