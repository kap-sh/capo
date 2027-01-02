"""Generated from Smithy shape ``com.amazonaws.iotwireless#ListMulticastGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.multicast_group_list
    import capo_iot_wireless.types.next_token


class ListMulticastGroupsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_iot_wireless.types.next_token.NextToken"]
    """<p>To retrieve the next set of results, the <code>nextToken</code> value from a previous response; otherwise <b>null</b> to receive the first set of results.</p>"""
    multicast_group_list: NotRequired[
        "capo_iot_wireless.types.multicast_group_list.MulticastGroupList"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListMulticastGroupsResponse:
    out: ListMulticastGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MulticastGroupList") is not None:
        import capo_iot_wireless.types.multicast_group_list

        out["multicast_group_list"] = (
            capo_iot_wireless.types.multicast_group_list._deserialize_json(
                data["MulticastGroupList"]
            )
        )
    return out
