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
def serialize_ec2_query(
    value: VolumeFailoverInfo, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "volume_id" in value:
        pairs.append((f"{key_prefix}VolumeId", str(value["volume_id"])))
    if "source_active_availability_zone" in value:
        pairs.append(
            (
                f"{key_prefix}SourceActiveAvailabilityZone",
                str(value["source_active_availability_zone"]),
            )
        )
    if "source_active_availability_zone_id" in value:
        pairs.append(
            (
                f"{key_prefix}SourceActiveAvailabilityZoneId",
                str(value["source_active_availability_zone_id"]),
            )
        )
    if "source_standby_availability_zones" in value:
        import capo_ec2.types.failover_availability_zone_list

        capo_ec2.types.failover_availability_zone_list.serialize_ec2_query(
            value["source_standby_availability_zones"],
            pairs,
            f"{key_prefix}SourceStandbyAvailabilityZoneSet",
        )
    if "target_active_availability_zone" in value:
        pairs.append(
            (
                f"{key_prefix}TargetActiveAvailabilityZone",
                str(value["target_active_availability_zone"]),
            )
        )
    if "target_active_availability_zone_id" in value:
        pairs.append(
            (
                f"{key_prefix}TargetActiveAvailabilityZoneId",
                str(value["target_active_availability_zone_id"]),
            )
        )
    if "target_standby_availability_zones" in value:
        import capo_ec2.types.failover_availability_zone_list

        capo_ec2.types.failover_availability_zone_list.serialize_ec2_query(
            value["target_standby_availability_zones"],
            pairs,
            f"{key_prefix}TargetStandbyAvailabilityZoneSet",
        )


def deserialize_ec2_query(el: Element) -> VolumeFailoverInfo:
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
            capo_ec2.types.failover_availability_zone_list.deserialize_ec2_query(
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
            capo_ec2.types.failover_availability_zone_list.deserialize_ec2_query(
                child_target_standby_availability_zones
            )
        )
    return out
