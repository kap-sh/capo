"""Generated from Smithy shape ``com.amazonaws.medialive#DescribeInputDeviceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of__string
    import capo_medialive.types.__string
    import capo_medialive.types.device_settings_sync_state
    import capo_medialive.types.device_update_status
    import capo_medialive.types.input_device_connection_state
    import capo_medialive.types.input_device_hd_settings
    import capo_medialive.types.input_device_network_settings
    import capo_medialive.types.input_device_output_type
    import capo_medialive.types.input_device_type
    import capo_medialive.types.input_device_uhd_settings
    import capo_medialive.types.tags


class DescribeInputDeviceResponse(TypedDict, closed=True):
    arn: NotRequired["capo_medialive.types.__string.__string"]
    """The unique ARN of the input device."""
    connection_state: NotRequired[
        "capo_medialive.types.input_device_connection_state.InputDeviceConnectionState"
    ]
    """The state of the connection between the input device and AWS."""
    device_settings_sync_state: NotRequired[
        "capo_medialive.types.device_settings_sync_state.DeviceSettingsSyncState"
    ]
    """The status of the action to synchronize the device configuration. If you change the configuration of the input device (for example, the maximum bitrate), MediaLive sends the new data to the device. The device might not update itself immediately. SYNCED means the device has updated its configuration. SYNCING means that it has not updated its configuration."""
    device_update_status: NotRequired[
        "capo_medialive.types.device_update_status.DeviceUpdateStatus"
    ]
    """The status of software on the input device."""
    hd_device_settings: NotRequired[
        "capo_medialive.types.input_device_hd_settings.InputDeviceHdSettings"
    ]
    """Settings that describe an input device that is type HD."""
    id: NotRequired["capo_medialive.types.__string.__string"]
    """The unique ID of the input device."""
    mac_address: NotRequired["capo_medialive.types.__string.__string"]
    """The network MAC address of the input device."""
    name: NotRequired["capo_medialive.types.__string.__string"]
    """A name that you specify for the input device."""
    network_settings: NotRequired[
        "capo_medialive.types.input_device_network_settings.InputDeviceNetworkSettings"
    ]
    """The network settings for the input device."""
    serial_number: NotRequired["capo_medialive.types.__string.__string"]
    """The unique serial number of the input device."""
    type: NotRequired["capo_medialive.types.input_device_type.InputDeviceType"]
    """The type of the input device."""
    uhd_device_settings: NotRequired[
        "capo_medialive.types.input_device_uhd_settings.InputDeviceUhdSettings"
    ]
    """Settings that describe an input device that is type UHD."""
    tags: NotRequired["capo_medialive.types.tags.Tags"]
    """A collection of key-value pairs."""
    availability_zone: NotRequired["capo_medialive.types.__string.__string"]
    """The Availability Zone associated with this input device."""
    medialive_input_arns: NotRequired[
        "capo_medialive.types.__list_of__string.__listOf__string"
    ]
    """An array of the ARNs for the MediaLive inputs attached to the device. Returned only if the outputType is MEDIALIVE_INPUT."""
    output_type: NotRequired[
        "capo_medialive.types.input_device_output_type.InputDeviceOutputType"
    ]
    """The output attachment type of the input device. Specifies MEDIACONNECT_FLOW if this device is the source for a MediaConnect flow. Specifies MEDIALIVE_INPUT if this device is the source for a MediaLive input."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeInputDeviceResponse:
    out: DescribeInputDeviceResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("connectionState") is not None:
        import capo_medialive.types.input_device_connection_state

        out["connection_state"] = (
            capo_medialive.types.input_device_connection_state._deserialize_json(
                data["connectionState"]
            )
        )
    if data.get("deviceSettingsSyncState") is not None:
        import capo_medialive.types.device_settings_sync_state

        out["device_settings_sync_state"] = (
            capo_medialive.types.device_settings_sync_state._deserialize_json(
                data["deviceSettingsSyncState"]
            )
        )
    if data.get("deviceUpdateStatus") is not None:
        import capo_medialive.types.device_update_status

        out["device_update_status"] = (
            capo_medialive.types.device_update_status._deserialize_json(
                data["deviceUpdateStatus"]
            )
        )
    if data.get("hdDeviceSettings") is not None:
        import capo_medialive.types.input_device_hd_settings

        out["hd_device_settings"] = (
            capo_medialive.types.input_device_hd_settings._deserialize_json(
                data["hdDeviceSettings"]
            )
        )
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("macAddress") is not None:
        out["mac_address"] = data["macAddress"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("networkSettings") is not None:
        import capo_medialive.types.input_device_network_settings

        out["network_settings"] = (
            capo_medialive.types.input_device_network_settings._deserialize_json(
                data["networkSettings"]
            )
        )
    if data.get("serialNumber") is not None:
        out["serial_number"] = data["serialNumber"]
    if data.get("type") is not None:
        import capo_medialive.types.input_device_type

        out["type"] = capo_medialive.types.input_device_type._deserialize_json(
            data["type"]
        )
    if data.get("uhdDeviceSettings") is not None:
        import capo_medialive.types.input_device_uhd_settings

        out["uhd_device_settings"] = (
            capo_medialive.types.input_device_uhd_settings._deserialize_json(
                data["uhdDeviceSettings"]
            )
        )
    if data.get("tags") is not None:
        import capo_medialive.types.tags

        out["tags"] = capo_medialive.types.tags._deserialize_json(data["tags"])
    if data.get("availabilityZone") is not None:
        out["availability_zone"] = data["availabilityZone"]
    if data.get("medialiveInputArns") is not None:
        import capo_medialive.types.__list_of__string

        out["medialive_input_arns"] = (
            capo_medialive.types.__list_of__string._deserialize_json(
                data["medialiveInputArns"]
            )
        )
    if data.get("outputType") is not None:
        import capo_medialive.types.input_device_output_type

        out["output_type"] = (
            capo_medialive.types.input_device_output_type._deserialize_json(
                data["outputType"]
            )
        )
    return out
