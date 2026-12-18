"""Generated from Smithy shape ``com.amazonaws.iotwireless#StartBulkDisassociateWirelessDeviceFromMulticastGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.multicast_group_id
    import capo_iot_wireless.types.query_string
    import capo_iot_wireless.types.tag_list


class StartBulkDisassociateWirelessDeviceFromMulticastGroupRequest(
    TypedDict, closed=True
):
    id: "capo_iot_wireless.types.multicast_group_id.MulticastGroupId"
    query_string: NotRequired["capo_iot_wireless.types.query_string.QueryString"]
    tags: NotRequired["capo_iot_wireless.types.tag_list.TagList"]


# --- restJson1 ser/de ---
def serialize_json(
    value: StartBulkDisassociateWirelessDeviceFromMulticastGroupRequest,
) -> dict:
    out: dict = {}
    if "query_string" in value:
        out["QueryString"] = value["query_string"]
    if "tags" in value:
        import capo_iot_wireless.types.tag_list

        out["Tags"] = capo_iot_wireless.types.tag_list.serialize_json(value["tags"])
    return out


def deserialize_json(
    data: dict,
) -> StartBulkDisassociateWirelessDeviceFromMulticastGroupRequest:
    out: StartBulkDisassociateWirelessDeviceFromMulticastGroupRequest = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("QueryString") is not None:
        out["query_string"] = data["QueryString"]
    if data.get("Tags") is not None:
        import capo_iot_wireless.types.tag_list

        out["tags"] = capo_iot_wireless.types.tag_list.deserialize_json(data["Tags"])
    return out
