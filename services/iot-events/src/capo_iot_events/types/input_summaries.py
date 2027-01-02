"""Generated from Smithy shape ``com.amazonaws.iotevents#InputSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_events.types.input_summary

InputSummaries: TypeAlias = list["capo_iot_events.types.input_summary.InputSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InputSummaries:
    import capo_iot_events.types.input_summary

    out: InputSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot_events.types.input_summary._deserialize_json(item))
    return out
