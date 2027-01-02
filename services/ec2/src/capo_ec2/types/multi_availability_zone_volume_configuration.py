"""Generated from Smithy shape ``com.amazonaws.ec2#MultiAvailabilityZoneVolumeConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.multi_az_configuration_type
    import capo_ec2.types.standby_volume_availability_zone_list


class MultiAvailabilityZoneVolumeConfiguration(TypedDict, closed=True):
    configuration_type: NotRequired[
        "capo_ec2.types.multi_az_configuration_type.MultiAzConfigurationType"
    ]
    """<p>The type of Multi-Availability Zone configuration for the volume.</p> <p>Valid values: <code>multi-az-1</code>. For this configuration, the volume is synchronously replicated to a standby replica in a second Availability Zone.</p>"""
    standby_availability_zones: NotRequired[
        "capo_ec2.types.standby_volume_availability_zone_list.StandbyVolumeAvailabilityZoneList"
    ]
    """<p>The standby Availability Zone of the Multi-Availability Zone volume.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: MultiAvailabilityZoneVolumeConfiguration,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "configuration_type" in value:
        import capo_ec2.types.multi_az_configuration_type

        capo_ec2.types.multi_az_configuration_type._serialize_ec2_query(
            value["configuration_type"], pairs, f"{key_prefix}ConfigurationType"
        )
    if "standby_availability_zones" in value:
        import capo_ec2.types.standby_volume_availability_zone_list

        capo_ec2.types.standby_volume_availability_zone_list._serialize_ec2_query(
            value["standby_availability_zones"],
            pairs,
            f"{key_prefix}StandbyAvailabilityZone",
        )


def _deserialize_ec2_query(el: Element) -> MultiAvailabilityZoneVolumeConfiguration:
    out: MultiAvailabilityZoneVolumeConfiguration = {}  # type: ignore[typeddict-item]
    child_configuration_type = el.find("configurationType")
    if child_configuration_type is not None:
        import capo_ec2.types.multi_az_configuration_type

        out["configuration_type"] = (
            capo_ec2.types.multi_az_configuration_type._deserialize_ec2_query(
                child_configuration_type
            )
        )
    child_standby_availability_zones = el.find("standbyAvailabilityZoneSet")
    if child_standby_availability_zones is not None:
        import capo_ec2.types.standby_volume_availability_zone_list

        out["standby_availability_zones"] = (
            capo_ec2.types.standby_volume_availability_zone_list._deserialize_ec2_query(
                child_standby_availability_zones
            )
        )
    return out
