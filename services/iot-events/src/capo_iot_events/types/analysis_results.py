"""Generated from Smithy shape ``com.amazonaws.iotevents#AnalysisResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_events.types.analysis_result

AnalysisResults: TypeAlias = list[
    "capo_iot_events.types.analysis_result.AnalysisResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnalysisResults:
    import capo_iot_events.types.analysis_result

    out: AnalysisResults = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot_events.types.analysis_result._deserialize_json(item))
    return out
