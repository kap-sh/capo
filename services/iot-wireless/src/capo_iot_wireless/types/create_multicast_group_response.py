"""Generated from Smithy shape ``com.amazonaws.iotwireless#CreateMulticastGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.multicast_group_arn
    import capo_iot_wireless.types.multicast_group_id


class CreateMulticastGroupResponse(TypedDict, closed=True):
    arn: NotRequired["capo_iot_wireless.types.multicast_group_arn.MulticastGroupArn"]
    id: NotRequired["capo_iot_wireless.types.multicast_group_id.MulticastGroupId"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateMulticastGroupResponse:
    out: CreateMulticastGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    return out
