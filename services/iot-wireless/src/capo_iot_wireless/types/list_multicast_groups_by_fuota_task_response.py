"""Generated from Smithy shape ``com.amazonaws.iotwireless#ListMulticastGroupsByFuotaTaskResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.multicast_group_list_by_fuota_task
    import capo_iot_wireless.types.next_token


class ListMulticastGroupsByFuotaTaskResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_iot_wireless.types.next_token.NextToken"]
    """<p>To retrieve the next set of results, the <code>nextToken</code> value from a previous response; otherwise <b>null</b> to receive the first set of results.</p>"""
    multicast_group_list: NotRequired[
        "capo_iot_wireless.types.multicast_group_list_by_fuota_task.MulticastGroupListByFuotaTask"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListMulticastGroupsByFuotaTaskResponse:
    out: ListMulticastGroupsByFuotaTaskResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MulticastGroupList") is not None:
        import capo_iot_wireless.types.multicast_group_list_by_fuota_task

        out["multicast_group_list"] = (
            capo_iot_wireless.types.multicast_group_list_by_fuota_task._deserialize_json(
                data["MulticastGroupList"]
            )
        )
    return out
