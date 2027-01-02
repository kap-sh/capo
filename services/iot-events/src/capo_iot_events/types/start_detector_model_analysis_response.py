"""Generated from Smithy shape ``com.amazonaws.iotevents#StartDetectorModelAnalysisResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events.types.analysis_id


class StartDetectorModelAnalysisResponse(TypedDict, closed=True):
    analysis_id: NotRequired["capo_iot_events.types.analysis_id.AnalysisId"]
    """<p>The ID that you can use to retrieve the analysis result.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartDetectorModelAnalysisResponse:
    out: StartDetectorModelAnalysisResponse = {}  # type: ignore[typeddict-item]
    if data.get("analysisId") is not None:
        out["analysis_id"] = data["analysisId"]
    return out
