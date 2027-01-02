"""Generated from Smithy shape ``com.amazonaws.ec2#VolumeFailoverInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.failover_availability_zone_list
    import capo_ec2.types.supplementary_availability_zone_id
    import capo_ec2.types.supplementary_availability_zone_name
    import capo_ec2.types.volume_id


class VolumeFailoverInfo(TypedDict, closed=True):
    volume_id: NotRequired["capo_ec2.types.volume_id.VolumeId"]
    """<p>The ID of the volume.</p>"""
    source_active_availability_zone: NotRequired[
        "capo_ec2.types.supplementary_availability_zone_name.SupplementaryAvailabilityZoneName"
    ]
    """<p>The name of the Availability Zone that was active before the failover.</p>"""
    source_active_availability_zone_id: NotRequired[
        "capo_ec2.types.supplementary_availability_zone_id.SupplementaryAvailabilityZoneId"
    ]
    """<p>The ID of the Availability Zone that was active before the failover.</p>"""
    source_standby_availability_zones: NotRequired[
        "capo_ec2.types.failover_availability_zone_list.FailoverAvailabilityZoneList"
    ]
    """<p>The Availability Zone that was standby before the failover. Each entry includes the Availability Zone name and ID.</p>"""
    target_active_availability_zone: NotRequired[
        "capo_ec2.types.supplementary_availability_zone_name.SupplementaryAvailabilityZoneName"
    ]
    """<p>The name of the Availability Zone that will become active after the failover.</p>"""
    target_active_availability_zone_id: NotRequired[
        "capo_ec2.types.supplementary_availability_zone_id.SupplementaryAvailabilityZoneId"
    ]
    """<p>The ID of the Availability Zone that will become active after the failover.</p>"""
    target_standby_availability_zones: NotRequired[
        "capo_ec2.types.failover_availability_zone_list.FailoverAvailabilityZoneList"
    ]
    """<p>The Availability Zone that will become standby after the failover. Each entry includes the Availability Zone name and ID.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VolumeFailoverInfo:
    out: VolumeFailoverInfo = {}  # type: ignore[typeddict-item]
    child_volume_id = el.find("volumeId")
    if child_volume_id is not None:
        out["volume_id"] = str(child_volume_id.text or "")
    child_source_active_availability_zone = el.find("sourceActiveAvailabilityZone")
    if child_source_active_availability_zone is not None:
        out["source_active_availability_zone"] = str(
            child_source_active_availability_zone.text or ""
        )
    child_source_active_availability_zone_id = el.find("sourceActiveAvailabilityZoneId")
    if child_source_active_availability_zone_id is not None:
        out["source_active_availability_zone_id"] = str(
            child_source_active_availability_zone_id.text or ""
        )
    child_source_standby_availability_zones = el.find(
        "sourceStandbyAvailabilityZoneSet"
    )
    if child_source_standby_availability_zones is not None:
        import capo_ec2.types.failover_availability_zone_list

        out["source_standby_availability_zones"] = (
            capo_ec2.types.failover_availability_zone_list._deserialize_ec2_query(
                child_source_standby_availability_zones
            )
        )
    child_target_active_availability_zone = el.find("targetActiveAvailabilityZone")
    if child_target_active_availability_zone is not None:
        out["target_active_availability_zone"] = str(
            child_target_active_availability_zone.text or ""
        )
    child_target_active_availability_zone_id = el.find("targetActiveAvailabilityZoneId")
    if child_target_active_availability_zone_id is not None:
        out["target_active_availability_zone_id"] = str(
            child_target_active_availability_zone_id.text or ""
        )
    child_target_standby_availability_zones = el.find(
        "targetStandbyAvailabilityZoneSet"
    )
    if child_target_standby_availability_zones is not None:
        import capo_ec2.types.failover_availability_zone_list

        out["target_standby_availability_zones"] = (
            capo_ec2.types.failover_availability_zone_list._deserialize_ec2_query(
                child_target_standby_availability_zones
            )
        )
    return out
