"""Generated from Smithy shape ``com.amazonaws.ec2#StandbyVolumeAvailabilityZoneList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.standby_volume_availability_zone

StandbyVolumeAvailabilityZoneList: TypeAlias = list[
    "capo_ec2.types.standby_volume_availability_zone.StandbyVolumeAvailabilityZone"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: StandbyVolumeAvailabilityZoneList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.standby_volume_availability_zone

        capo_ec2.types.standby_volume_availability_zone._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )


def _deserialize_ec2_query(el: Element) -> StandbyVolumeAvailabilityZoneList:
    import capo_ec2.types.standby_volume_availability_zone

    out: StandbyVolumeAvailabilityZoneList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.standby_volume_availability_zone._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> StandbyVolumeAvailabilityZoneList:
    import capo_ec2.types.standby_volume_availability_zone

    out: StandbyVolumeAvailabilityZoneList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.standby_volume_availability_zone._deserialize_ec2_query(
                child
            )
        )
    return out
