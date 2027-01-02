"""Generated from Smithy shape ``com.amazonaws.iotwireless#ListQueuedMessagesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.downlink_queue_messages_list
    import capo_iot_wireless.types.next_token


class ListQueuedMessagesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_iot_wireless.types.next_token.NextToken"]
    """<p>To retrieve the next set of results, the <code>nextToken</code> value from a previous response; otherwise <b>null</b> to receive the first set of results.</p>"""
    downlink_queue_messages_list: NotRequired[
        "capo_iot_wireless.types.downlink_queue_messages_list.DownlinkQueueMessagesList"
    ]
    """<p>The messages in the downlink queue.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListQueuedMessagesResponse:
    out: ListQueuedMessagesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("DownlinkQueueMessagesList") is not None:
        import capo_iot_wireless.types.downlink_queue_messages_list

        out["downlink_queue_messages_list"] = (
            capo_iot_wireless.types.downlink_queue_messages_list._deserialize_json(
                data["DownlinkQueueMessagesList"]
            )
        )
    return out
