"""Generated from Smithy shape ``com.amazonaws.ec2#MultiAvailabilityZoneVolumeConfigurationModifyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.multi_az_configuration_type
    import capo_ec2.types.standby_volume_availability_zones_request_list


class MultiAvailabilityZoneVolumeConfigurationModifyRequest(TypedDict, closed=True):
    configuration_type: NotRequired[
        "capo_ec2.types.multi_az_configuration_type.MultiAzConfigurationType"
    ]
    """<p>The type of Multi-Availability Zone configuration for the volume. To change the standby Availability Zone, you do not need to specify this parameter, only <code>StandbyAvailabilityZones</code>.</p> <p>Valid values: <code>multi-az-1</code> </p>"""
    force_detach_standby: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Specifies whether to force-detach the volume from any instance in the current standby Availability Zone as part of relocating the standby replica. Before EBS can relocate the standby replica, the volume must be detached from the current standby Availability Zone. Set this parameter to <code>true</code> to have EBS detach it for you instead of detaching it yourself first. If the volume is attached and you do not set this parameter, the request fails. Setting it to <code>true</code> is highly recommended when the standby Availability Zone is unavailable, because a normal detach might not complete.</p>"""
    standby_availability_zones: NotRequired[
        "capo_ec2.types.standby_volume_availability_zones_request_list.StandbyVolumeAvailabilityZonesRequestList"
    ]
    """<p>The Availability Zone to move the standby replica to. You must specify exactly one.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: MultiAvailabilityZoneVolumeConfigurationModifyRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "configuration_type" in value:
        import capo_ec2.types.multi_az_configuration_type

        capo_ec2.types.multi_az_configuration_type._serialize_ec2_query(
            value["configuration_type"], pairs, f"{key_prefix}ConfigurationType"
        )
    if "force_detach_standby" in value:
        pairs.append(
            (
                f"{key_prefix}ForceDetachStandby",
                "true" if value["force_detach_standby"] else "false",
            )
        )
    if "standby_availability_zones" in value:
        import capo_ec2.types.standby_volume_availability_zones_request_list

        capo_ec2.types.standby_volume_availability_zones_request_list._serialize_ec2_query(
            value["standby_availability_zones"],
            pairs,
            f"{key_prefix}StandbyAvailabilityZone",
        )
