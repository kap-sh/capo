"""Generated from Smithy shape ``com.amazonaws.iotdataplane#RetainedMessageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_data_plane.types.retained_message_summary

RetainedMessageList: TypeAlias = list[
    "capo_iot_data_plane.types.retained_message_summary.RetainedMessageSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RetainedMessageList:
    import capo_iot_data_plane.types.retained_message_summary

    out: RetainedMessageList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_data_plane.types.retained_message_summary._deserialize_json(item)
        )
    return out
