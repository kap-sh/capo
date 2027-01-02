"""Generated from Smithy shape ``com.amazonaws.iotevents#DetectorModelVersionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_events.types.detector_model_version_summary

DetectorModelVersionSummaries: TypeAlias = list[
    "capo_iot_events.types.detector_model_version_summary.DetectorModelVersionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DetectorModelVersionSummaries:
    import capo_iot_events.types.detector_model_version_summary

    out: DetectorModelVersionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_events.types.detector_model_version_summary._deserialize_json(item)
        )
    return out
