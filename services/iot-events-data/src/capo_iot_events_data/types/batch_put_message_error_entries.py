"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#BatchPutMessageErrorEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_events_data.types.batch_put_message_error_entry

BatchPutMessageErrorEntries: TypeAlias = list[
    "capo_iot_events_data.types.batch_put_message_error_entry.BatchPutMessageErrorEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchPutMessageErrorEntries:
    import capo_iot_events_data.types.batch_put_message_error_entry

    out: BatchPutMessageErrorEntries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_events_data.types.batch_put_message_error_entry._deserialize_json(
                item
            )
        )
    return out
