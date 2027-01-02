"""Generated from Smithy shape ``com.amazonaws.iotevents#ListDetectorModelsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events.types.detector_model_summaries
    import capo_iot_events.types.next_token


class ListDetectorModelsResponse(TypedDict, closed=True):
    detector_model_summaries: NotRequired[
        "capo_iot_events.types.detector_model_summaries.DetectorModelSummaries"
    ]
    """<p>Summary information about the detector models.</p>"""
    next_token: NotRequired["capo_iot_events.types.next_token.NextToken"]
    """<p>The token that you can use to return the next set of results, or <code>null</code> if there are no more results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDetectorModelsResponse:
    out: ListDetectorModelsResponse = {}  # type: ignore[typeddict-item]
    if data.get("detectorModelSummaries") is not None:
        import capo_iot_events.types.detector_model_summaries

        out["detector_model_summaries"] = (
            capo_iot_events.types.detector_model_summaries._deserialize_json(
                data["detectorModelSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
