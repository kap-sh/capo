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
def _serialize_json(
    value: StartBulkDisassociateWirelessDeviceFromMulticastGroupRequest,
) -> dict:
    out: dict = {}
    if "query_string" in value:
        out["QueryString"] = value["query_string"]
    if "tags" in value:
        import capo_iot_wireless.types.tag_list

        out["Tags"] = capo_iot_wireless.types.tag_list._serialize_json(value["tags"])
    return out
