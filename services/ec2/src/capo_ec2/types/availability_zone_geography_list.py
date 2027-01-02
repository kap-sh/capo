"""Generated from Smithy shape ``com.amazonaws.ec2#AvailabilityZoneGeographyList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.availability_zone_geography

AvailabilityZoneGeographyList: TypeAlias = list[
    "capo_ec2.types.availability_zone_geography.AvailabilityZoneGeography"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AvailabilityZoneGeographyList:
    import capo_ec2.types.availability_zone_geography

    out: AvailabilityZoneGeographyList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.availability_zone_geography._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> AvailabilityZoneGeographyList:
    import capo_ec2.types.availability_zone_geography

    out: AvailabilityZoneGeographyList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.availability_zone_geography._deserialize_ec2_query(child)
        )
    return out
