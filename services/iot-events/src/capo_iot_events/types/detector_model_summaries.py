"""Generated from Smithy shape ``com.amazonaws.iotevents#DetectorModelSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_events.types.detector_model_summary

DetectorModelSummaries: TypeAlias = list[
    "capo_iot_events.types.detector_model_summary.DetectorModelSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DetectorModelSummaries:
    import capo_iot_events.types.detector_model_summary

    out: DetectorModelSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot_events.types.detector_model_summary._deserialize_json(item))
    return out
