"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#DescribeDeviceOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_snow_device_management.types.capacity_list
    import capo_snow_device_management.types.managed_device_id
    import capo_snow_device_management.types.physical_network_interface_list
    import capo_snow_device_management.types.software_information
    import capo_snow_device_management.types.tag_map
    import capo_snow_device_management.types.unlock_state


class DescribeDeviceOutput(TypedDict, closed=True):
    last_reached_out_at: NotRequired["datetime.datetime"]
    """<p>When the device last contacted the Amazon Web Services Cloud. Indicates that the device is online.</p>"""
    last_updated_at: NotRequired["datetime.datetime"]
    """<p>When the device last pushed an update to the Amazon Web Services Cloud. Indicates when the device cache was refreshed.</p>"""
    tags: NotRequired["capo_snow_device_management.types.tag_map.TagMap"]
    """<p>Optional metadata that you assign to a resource. You can use tags to categorize a resource in different ways, such as by purpose, owner, or environment. </p>"""
    managed_device_id: NotRequired[
        "capo_snow_device_management.types.managed_device_id.ManagedDeviceId"
    ]
    """<p>The ID of the device that you checked the information for.</p>"""
    managed_device_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the device.</p>"""
    device_type: NotRequired["str"]
    """<p>The type of Amazon Web Services Snow Family device.</p>"""
    associated_with_job: NotRequired["str"]
    """<p>The ID of the job used when ordering the device.</p>"""
    device_state: NotRequired[
        "capo_snow_device_management.types.unlock_state.UnlockState"
    ]
    """<p>The current state of the device.</p>"""
    physical_network_interfaces: NotRequired[
        "capo_snow_device_management.types.physical_network_interface_list.PhysicalNetworkInterfaceList"
    ]
    """<p>The network interfaces available on the device.</p>"""
    device_capacities: NotRequired[
        "capo_snow_device_management.types.capacity_list.CapacityList"
    ]
    """<p>The hardware specifications of the device. </p>"""
    software: NotRequired[
        "capo_snow_device_management.types.software_information.SoftwareInformation"
    ]
    """<p>The software installed on the device.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeDeviceOutput:
    out: DescribeDeviceOutput = {}  # type: ignore[typeddict-item]
    if data.get("lastReachedOutAt") is not None:
        import capo_snow_device_management.types._prelude.timestamp

        out["last_reached_out_at"] = (
            capo_snow_device_management.types._prelude.timestamp._deserialize_json(
                data["lastReachedOutAt"]
            )
        )
    if data.get("lastUpdatedAt") is not None:
        import capo_snow_device_management.types._prelude.timestamp

        out["last_updated_at"] = (
            capo_snow_device_management.types._prelude.timestamp._deserialize_json(
                data["lastUpdatedAt"]
            )
        )
    if data.get("tags") is not None:
        import capo_snow_device_management.types.tag_map

        out["tags"] = capo_snow_device_management.types.tag_map._deserialize_json(
            data["tags"]
        )
    if data.get("managedDeviceId") is not None:
        out["managed_device_id"] = data["managedDeviceId"]
    if data.get("managedDeviceArn") is not None:
        out["managed_device_arn"] = data["managedDeviceArn"]
    if data.get("deviceType") is not None:
        out["device_type"] = data["deviceType"]
    if data.get("associatedWithJob") is not None:
        out["associated_with_job"] = data["associatedWithJob"]
    if data.get("deviceState") is not None:
        out["device_state"] = data["deviceState"]
    if data.get("physicalNetworkInterfaces") is not None:
        import capo_snow_device_management.types.physical_network_interface_list

        out["physical_network_interfaces"] = (
            capo_snow_device_management.types.physical_network_interface_list._deserialize_json(
                data["physicalNetworkInterfaces"]
            )
        )
    if data.get("deviceCapacities") is not None:
        import capo_snow_device_management.types.capacity_list

        out["device_capacities"] = (
            capo_snow_device_management.types.capacity_list._deserialize_json(
                data["deviceCapacities"]
            )
        )
    if data.get("software") is not None:
        import capo_snow_device_management.types.software_information

        out["software"] = (
            capo_snow_device_management.types.software_information._deserialize_json(
                data["software"]
            )
        )
    return out
