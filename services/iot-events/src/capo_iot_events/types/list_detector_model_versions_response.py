"""Generated from Smithy shape ``com.amazonaws.iotevents#ListDetectorModelVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events.types.detector_model_version_summaries
    import capo_iot_events.types.next_token


class ListDetectorModelVersionsResponse(TypedDict, closed=True):
    detector_model_version_summaries: NotRequired[
        "capo_iot_events.types.detector_model_version_summaries.DetectorModelVersionSummaries"
    ]
    """<p>Summary information about the detector model versions.</p>"""
    next_token: NotRequired["capo_iot_events.types.next_token.NextToken"]
    """<p>The token that you can use to return the next set of results, or <code>null</code> if there are no more results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDetectorModelVersionsResponse:
    out: ListDetectorModelVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("detectorModelVersionSummaries") is not None:
        import capo_iot_events.types.detector_model_version_summaries

        out["detector_model_version_summaries"] = (
            capo_iot_events.types.detector_model_version_summaries._deserialize_json(
                data["detectorModelVersionSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
