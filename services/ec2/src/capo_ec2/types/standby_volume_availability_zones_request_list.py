"""Generated from Smithy shape ``com.amazonaws.ec2#StandbyVolumeAvailabilityZonesRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.standby_volume_availability_zone_request

StandbyVolumeAvailabilityZonesRequestList: TypeAlias = list[
    "capo_ec2.types.standby_volume_availability_zone_request.StandbyVolumeAvailabilityZoneRequest"
]


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: StandbyVolumeAvailabilityZonesRequestList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.standby_volume_availability_zone_request

        capo_ec2.types.standby_volume_availability_zone_request.serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )


def deserialize_ec2_query(el: Element) -> StandbyVolumeAvailabilityZonesRequestList:
    import capo_ec2.types.standby_volume_availability_zone_request

    out: StandbyVolumeAvailabilityZonesRequestList = []
    for child in el.findall("StandbyAvailabilityZone"):
        out.append(
            capo_ec2.types.standby_volume_availability_zone_request.deserialize_ec2_query(
                child
            )
        )
    return out


def deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> StandbyVolumeAvailabilityZonesRequestList:
    import capo_ec2.types.standby_volume_availability_zone_request

    out: StandbyVolumeAvailabilityZonesRequestList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.standby_volume_availability_zone_request.deserialize_ec2_query(
                child
            )
        )
    return out
