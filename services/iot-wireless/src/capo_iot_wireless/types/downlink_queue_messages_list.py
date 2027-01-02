"""Generated from Smithy shape ``com.amazonaws.iotwireless#DownlinkQueueMessagesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_wireless.types.downlink_queue_message

DownlinkQueueMessagesList: TypeAlias = list[
    "capo_iot_wireless.types.downlink_queue_message.DownlinkQueueMessage"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DownlinkQueueMessagesList:
    import capo_iot_wireless.types.downlink_queue_message

    out: DownlinkQueueMessagesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_wireless.types.downlink_queue_message._deserialize_json(item)
        )
    return out
