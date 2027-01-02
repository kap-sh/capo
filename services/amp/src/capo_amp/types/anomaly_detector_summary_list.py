"""Generated from Smithy shape ``com.amazonaws.amp#AnomalyDetectorSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amp.types.anomaly_detector_summary

AnomalyDetectorSummaryList: TypeAlias = list[
    "capo_amp.types.anomaly_detector_summary.AnomalyDetectorSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnomalyDetectorSummaryList:
    import capo_amp.types.anomaly_detector_summary

    out: AnomalyDetectorSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amp.types.anomaly_detector_summary._deserialize_json(item))
    return out
