"""Generated from Smithy shape ``com.amazonaws.iotwireless#GetFuotaTaskResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.created_at
    import capo_iot_wireless.types.description
    import capo_iot_wireless.types.file_descriptor
    import capo_iot_wireless.types.firmware_update_image
    import capo_iot_wireless.types.firmware_update_role
    import capo_iot_wireless.types.fragment_interval_ms
    import capo_iot_wireless.types.fragment_size_bytes
    import capo_iot_wireless.types.fuota_task_arn
    import capo_iot_wireless.types.fuota_task_id
    import capo_iot_wireless.types.fuota_task_name
    import capo_iot_wireless.types.fuota_task_status
    import capo_iot_wireless.types.lo_ra_wan_fuota_task_get_info
    import capo_iot_wireless.types.redundancy_percent


class GetFuotaTaskResponse(TypedDict, closed=True):
    arn: NotRequired["capo_iot_wireless.types.fuota_task_arn.FuotaTaskArn"]
    id: NotRequired["capo_iot_wireless.types.fuota_task_id.FuotaTaskId"]
    status: NotRequired["capo_iot_wireless.types.fuota_task_status.FuotaTaskStatus"]
    name: NotRequired["capo_iot_wireless.types.fuota_task_name.FuotaTaskName"]
    description: NotRequired["capo_iot_wireless.types.description.Description"]
    lo_ra_wan: NotRequired[
        "capo_iot_wireless.types.lo_ra_wan_fuota_task_get_info.LoRaWANFuotaTaskGetInfo"
    ]
    firmware_update_image: NotRequired[
        "capo_iot_wireless.types.firmware_update_image.FirmwareUpdateImage"
    ]
    firmware_update_role: NotRequired[
        "capo_iot_wireless.types.firmware_update_role.FirmwareUpdateRole"
    ]
    created_at: NotRequired["capo_iot_wireless.types.created_at.CreatedAt"]
    redundancy_percent: NotRequired[
        "capo_iot_wireless.types.redundancy_percent.RedundancyPercent"
    ]
    fragment_size_bytes: NotRequired[
        "capo_iot_wireless.types.fragment_size_bytes.FragmentSizeBytes"
    ]
    fragment_interval_ms: NotRequired[
        "capo_iot_wireless.types.fragment_interval_ms.FragmentIntervalMS"
    ]
    descriptor: NotRequired["capo_iot_wireless.types.file_descriptor.FileDescriptor"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetFuotaTaskResponse:
    out: GetFuotaTaskResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Status") is not None:
        import capo_iot_wireless.types.fuota_task_status

        out["status"] = capo_iot_wireless.types.fuota_task_status._deserialize_json(
            data["Status"]
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("LoRaWAN") is not None:
        import capo_iot_wireless.types.lo_ra_wan_fuota_task_get_info

        out["lo_ra_wan"] = (
            capo_iot_wireless.types.lo_ra_wan_fuota_task_get_info._deserialize_json(
                data["LoRaWAN"]
            )
        )
    if data.get("FirmwareUpdateImage") is not None:
        out["firmware_update_image"] = data["FirmwareUpdateImage"]
    if data.get("FirmwareUpdateRole") is not None:
        out["firmware_update_role"] = data["FirmwareUpdateRole"]
    if data.get("CreatedAt") is not None:
        import capo_iot_wireless.types.created_at

        out["created_at"] = capo_iot_wireless.types.created_at._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("RedundancyPercent") is not None:
        out["redundancy_percent"] = data["RedundancyPercent"]
    if data.get("FragmentSizeBytes") is not None:
        out["fragment_size_bytes"] = data["FragmentSizeBytes"]
    if data.get("FragmentIntervalMS") is not None:
        out["fragment_interval_ms"] = data["FragmentIntervalMS"]
    if data.get("Descriptor") is not None:
        out["descriptor"] = data["Descriptor"]
    return out
