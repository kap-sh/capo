"""Generated from Smithy shape ``com.amazonaws.iotwireless#GetMulticastGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.created_at
    import capo_iot_wireless.types.description
    import capo_iot_wireless.types.lo_ra_wan_multicast_get
    import capo_iot_wireless.types.multicast_group_arn
    import capo_iot_wireless.types.multicast_group_id
    import capo_iot_wireless.types.multicast_group_name
    import capo_iot_wireless.types.multicast_group_status


class GetMulticastGroupResponse(TypedDict, closed=True):
    arn: NotRequired["capo_iot_wireless.types.multicast_group_arn.MulticastGroupArn"]
    id: NotRequired["capo_iot_wireless.types.multicast_group_id.MulticastGroupId"]
    name: NotRequired["capo_iot_wireless.types.multicast_group_name.MulticastGroupName"]
    description: NotRequired["capo_iot_wireless.types.description.Description"]
    status: NotRequired[
        "capo_iot_wireless.types.multicast_group_status.MulticastGroupStatus"
    ]
    lo_ra_wan: NotRequired[
        "capo_iot_wireless.types.lo_ra_wan_multicast_get.LoRaWANMulticastGet"
    ]
    created_at: NotRequired["capo_iot_wireless.types.created_at.CreatedAt"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMulticastGroupResponse:
    out: GetMulticastGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("LoRaWAN") is not None:
        import capo_iot_wireless.types.lo_ra_wan_multicast_get

        out["lo_ra_wan"] = (
            capo_iot_wireless.types.lo_ra_wan_multicast_get._deserialize_json(
                data["LoRaWAN"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_iot_wireless.types.created_at

        out["created_at"] = capo_iot_wireless.types.created_at._deserialize_json(
            data["CreatedAt"]
        )
    return out
