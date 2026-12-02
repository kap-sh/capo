"""Generated from Smithy shape ``com.amazonaws.ec2#MultiAvailabilityZoneVolumeConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.multi_az_configuration_type
    import capo_ec2.types.standby_volume_availability_zones_request_list


class MultiAvailabilityZoneVolumeConfigurationRequest(TypedDict, closed=True):
    configuration_type: NotRequired[
        "capo_ec2.types.multi_az_configuration_type.MultiAzConfigurationType"
    ]
    """<p>The type of Multi-Availability Zone configuration for the volume.</p> <p>Valid values: <code>multi-az-1</code>. For this configuration, the volume is synchronously replicated to a standby replica in a second Availability Zone.</p>"""
    standby_availability_zones: NotRequired[
        "capo_ec2.types.standby_volume_availability_zones_request_list.StandbyVolumeAvailabilityZonesRequestList"
    ]
    """<p>The standby Availability Zone for the Multi-Availability Zone volume. You must specify exactly one.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: MultiAvailabilityZoneVolumeConfigurationRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "configuration_type" in value:
        import capo_ec2.types.multi_az_configuration_type

        capo_ec2.types.multi_az_configuration_type.serialize_ec2_query(
            value["configuration_type"], pairs, f"{key_prefix}ConfigurationType"
        )
    if "standby_availability_zones" in value:
        import capo_ec2.types.standby_volume_availability_zones_request_list

        capo_ec2.types.standby_volume_availability_zones_request_list.serialize_ec2_query(
            value["standby_availability_zones"],
            pairs,
            f"{key_prefix}StandbyAvailabilityZone",
        )


def deserialize_ec2_query(
    el: Element,
) -> MultiAvailabilityZoneVolumeConfigurationRequest:
    out: MultiAvailabilityZoneVolumeConfigurationRequest = {}  # type: ignore[typeddict-item]
    child_configuration_type = el.find("ConfigurationType")
    if child_configuration_type is not None:
        import capo_ec2.types.multi_az_configuration_type

        out["configuration_type"] = (
            capo_ec2.types.multi_az_configuration_type.deserialize_ec2_query(
                child_configuration_type
            )
        )
    child_standby_availability_zones = el.find("StandbyAvailabilityZone")
    if child_standby_availability_zones is not None:
        import capo_ec2.types.standby_volume_availability_zones_request_list

        out["standby_availability_zones"] = (
            capo_ec2.types.standby_volume_availability_zones_request_list.deserialize_ec2_query(
                child_standby_availability_zones
            )
        )
    return out
