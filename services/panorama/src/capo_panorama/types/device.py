"""Generated from Smithy shape ``com.amazonaws.panorama#Device``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.created_time
    import capo_panorama.types.current_software
    import capo_panorama.types.description
    import capo_panorama.types.device_aggregated_status
    import capo_panorama.types.device_brand
    import capo_panorama.types.device_id
    import capo_panorama.types.device_name
    import capo_panorama.types.device_status
    import capo_panorama.types.device_type
    import capo_panorama.types.last_updated_time
    import capo_panorama.types.latest_device_job
    import capo_panorama.types.lease_expiration_time
    import capo_panorama.types.tag_map


class Device(TypedDict, closed=True):
    device_id: NotRequired["capo_panorama.types.device_id.DeviceId"]
    """<p>The device's ID.</p>"""
    name: NotRequired["capo_panorama.types.device_name.DeviceName"]
    """<p>The device's name.</p>"""
    created_time: NotRequired["capo_panorama.types.created_time.CreatedTime"]
    """<p>When the device was created.</p>"""
    provisioning_status: NotRequired["capo_panorama.types.device_status.DeviceStatus"]
    """<p>The device's provisioning status.</p>"""
    last_updated_time: NotRequired[
        "capo_panorama.types.last_updated_time.LastUpdatedTime"
    ]
    """<p>When the device was updated.</p>"""
    lease_expiration_time: NotRequired[
        "capo_panorama.types.lease_expiration_time.LeaseExpirationTime"
    ]
    """<p>The device's lease expiration time.</p>"""
    brand: NotRequired["capo_panorama.types.device_brand.DeviceBrand"]
    """<p>The device's maker.</p>"""
    current_software: NotRequired[
        "capo_panorama.types.current_software.CurrentSoftware"
    ]
    """<p>A device's current software.</p>"""
    description: NotRequired["capo_panorama.types.description.Description"]
    """<p>A description for the device.</p>"""
    tags: NotRequired["capo_panorama.types.tag_map.TagMap"]
    """<p>The device's tags.</p>"""
    type: NotRequired["capo_panorama.types.device_type.DeviceType"]
    """<p>The device's type.</p>"""
    latest_device_job: NotRequired[
        "capo_panorama.types.latest_device_job.LatestDeviceJob"
    ]
    """<p>A device's latest job. Includes the target image version, and the update job status.</p>"""
    device_aggregated_status: NotRequired[
        "capo_panorama.types.device_aggregated_status.DeviceAggregatedStatus"
    ]
    """<p>A device's aggregated status. Including the device's connection status, provisioning status, and lease status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Device:
    out: Device = {}  # type: ignore[typeddict-item]
    if data.get("DeviceId") is not None:
        out["device_id"] = data["DeviceId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("CreatedTime") is not None:
        import capo_panorama.types.created_time

        out["created_time"] = capo_panorama.types.created_time._deserialize_json(
            data["CreatedTime"]
        )
    if data.get("ProvisioningStatus") is not None:
        out["provisioning_status"] = data["ProvisioningStatus"]
    if data.get("LastUpdatedTime") is not None:
        import capo_panorama.types.last_updated_time

        out["last_updated_time"] = (
            capo_panorama.types.last_updated_time._deserialize_json(
                data["LastUpdatedTime"]
            )
        )
    if data.get("LeaseExpirationTime") is not None:
        import capo_panorama.types.lease_expiration_time

        out["lease_expiration_time"] = (
            capo_panorama.types.lease_expiration_time._deserialize_json(
                data["LeaseExpirationTime"]
            )
        )
    if data.get("Brand") is not None:
        out["brand"] = data["Brand"]
    if data.get("CurrentSoftware") is not None:
        out["current_software"] = data["CurrentSoftware"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Tags") is not None:
        import capo_panorama.types.tag_map

        out["tags"] = capo_panorama.types.tag_map._deserialize_json(data["Tags"])
    if data.get("Type") is not None:
        out["type"] = data["Type"]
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
