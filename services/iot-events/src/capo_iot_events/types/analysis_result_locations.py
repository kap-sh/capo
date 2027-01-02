"""Generated from Smithy shape ``com.amazonaws.iotevents#AnalysisResultLocations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_events.types.analysis_result_location

AnalysisResultLocations: TypeAlias = list[
    "capo_iot_events.types.analysis_result_location.AnalysisResultLocation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnalysisResultLocations:
    import capo_iot_events.types.analysis_result_location

    out: AnalysisResultLocations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_events.types.analysis_result_location._deserialize_json(item)
        )
    return out
