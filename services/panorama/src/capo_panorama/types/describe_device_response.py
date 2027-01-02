"""Generated from Smithy shape ``com.amazonaws.panorama#DescribeDeviceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.alternate_softwares
    import capo_panorama.types.created_time
    import capo_panorama.types.current_software
    import capo_panorama.types.description
    import capo_panorama.types.device_aggregated_status
    import capo_panorama.types.device_arn
    import capo_panorama.types.device_brand
    import capo_panorama.types.device_connection_status
    import capo_panorama.types.device_id
    import capo_panorama.types.device_name
    import capo_panorama.types.device_serial_number
    import capo_panorama.types.device_status
    import capo_panorama.types.device_type
    import capo_panorama.types.latest_alternate_software
    import capo_panorama.types.latest_device_job
    import capo_panorama.types.latest_software
    import capo_panorama.types.lease_expiration_time
    import capo_panorama.types.network_payload
    import capo_panorama.types.network_status
    import capo_panorama.types.tag_map


class DescribeDeviceResponse(TypedDict, closed=True):
    device_id: NotRequired["capo_panorama.types.device_id.DeviceId"]
    """<p>The device's ID.</p>"""
    name: NotRequired["capo_panorama.types.device_name.DeviceName"]
    """<p>The device's name.</p>"""
    arn: NotRequired["capo_panorama.types.device_arn.DeviceArn"]
    """<p>The device's ARN.</p>"""
    description: NotRequired["capo_panorama.types.description.Description"]
    """<p>The device's description.</p>"""
    type: NotRequired["capo_panorama.types.device_type.DeviceType"]
    """<p>The device's type.</p>"""
    device_connection_status: NotRequired[
        "capo_panorama.types.device_connection_status.DeviceConnectionStatus"
    ]
    """<p>The device's connection status.</p>"""
    created_time: NotRequired["capo_panorama.types.created_time.CreatedTime"]
    """<p>When the device was created.</p>"""
    provisioning_status: NotRequired["capo_panorama.types.device_status.DeviceStatus"]
    """<p>The device's provisioning status.</p>"""
    latest_software: NotRequired["capo_panorama.types.latest_software.LatestSoftware"]
    """<p>The latest software version available for the device.</p>"""
    current_software: NotRequired[
        "capo_panorama.types.current_software.CurrentSoftware"
    ]
    """<p>The device's current software version.</p>"""
    serial_number: NotRequired[
        "capo_panorama.types.device_serial_number.DeviceSerialNumber"
    ]
    """<p>The device's serial number.</p>"""
    tags: NotRequired["capo_panorama.types.tag_map.TagMap"]
    """<p>The device's tags.</p>"""
    networking_configuration: NotRequired[
        "capo_panorama.types.network_payload.NetworkPayload"
    ]
    """<p>The device's networking configuration.</p>"""
    current_networking_status: NotRequired[
        "capo_panorama.types.network_status.NetworkStatus"
    ]
    """<p>The device's networking status.</p>"""
    lease_expiration_time: NotRequired[
        "capo_panorama.types.lease_expiration_time.LeaseExpirationTime"
    ]
    """<p>The device's lease expiration time.</p>"""
    alternate_softwares: NotRequired[
        "capo_panorama.types.alternate_softwares.AlternateSoftwares"
    ]
    """<p>Beta software releases available for the device.</p>"""
    latest_alternate_software: NotRequired[
        "capo_panorama.types.latest_alternate_software.LatestAlternateSoftware"
    ]
    """<p>The most recent beta software release.</p>"""
    brand: NotRequired["capo_panorama.types.device_brand.DeviceBrand"]
    """<p>The device's maker.</p>"""
    latest_device_job: NotRequired[
        "capo_panorama.types.latest_device_job.LatestDeviceJob"
    ]
    """<p>A device's latest job. Includes the target image version, and the job status.</p>"""
    device_aggregated_status: NotRequired[
        "capo_panorama.types.device_aggregated_status.DeviceAggregatedStatus"
    ]
    """<p>A device's aggregated status. Including the device's connection status, provisioning status, and lease status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeDeviceResponse:
    out: DescribeDeviceResponse = {}  # type: ignore[typeddict-item]
    if data.get("DeviceId") is not None:
        out["device_id"] = data["DeviceId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("DeviceConnectionStatus") is not None:
        out["device_connection_status"] = data["DeviceConnectionStatus"]
    if data.get("CreatedTime") is not None:
        import capo_panorama.types.created_time

        out["created_time"] = capo_panorama.types.created_time._deserialize_json(
            data["CreatedTime"]
        )
    if data.get("ProvisioningStatus") is not None:
        out["provisioning_status"] = data["ProvisioningStatus"]
    if data.get("LatestSoftware") is not None:
        out["latest_software"] = data["LatestSoftware"]
    if data.get("CurrentSoftware") is not None:
        out["current_software"] = data["CurrentSoftware"]
    if data.get("SerialNumber") is not None:
        out["serial_number"] = data["SerialNumber"]
    if data.get("Tags") is not None:
        import capo_panorama.types.tag_map

        out["tags"] = capo_panorama.types.tag_map._deserialize_json(data["Tags"])
    if data.get("NetworkingConfiguration") is not None:
        import capo_panorama.types.network_payload

        out["networking_configuration"] = (
            capo_panorama.types.network_payload._deserialize_json(
                data["NetworkingConfiguration"]
            )
        )
    if data.get("CurrentNetworkingStatus") is not None:
        import capo_panorama.types.network_status

        out["current_networking_status"] = (
            capo_panorama.types.network_status._deserialize_json(
                data["CurrentNetworkingStatus"]
            )
        )
    if data.get("LeaseExpirationTime") is not None:
        import capo_panorama.types.lease_expiration_time

        out["lease_expiration_time"] = (
            capo_panorama.types.lease_expiration_time._deserialize_json(
                data["LeaseExpirationTime"]
            )
        )
    if data.get("AlternateSoftwares") is not None:
        import capo_panorama.types.alternate_softwares

        out["alternate_softwares"] = (
            capo_panorama.types.alternate_softwares._deserialize_json(
                data["AlternateSoftwares"]
            )
        )
    if data.get("LatestAlternateSoftware") is not None:
        out["latest_alternate_software"] = data["LatestAlternateSoftware"]
    if data.get("Brand") is not None:
        out["brand"] = data["Brand"]
    if data.get("LatestDeviceJob") is not None:
        import capo_panorama.types.latest_device_job

        out["latest_device_job"] = (
            capo_panorama.types.latest_device_job._deserialize_json(
                data["LatestDeviceJob"]
            )
        )
    if data.get("DeviceAggregatedStatus") is not None:
        out["device_aggregated_status"] = data["DeviceAggregatedStatus"]
    return out
