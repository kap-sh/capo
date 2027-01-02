"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#ListDetectorsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events_data.types.detector_summaries
    import capo_iot_events_data.types.next_token


class ListDetectorsResponse(TypedDict, closed=True):
    detector_summaries: NotRequired[
        "capo_iot_events_data.types.detector_summaries.DetectorSummaries"
    ]
    """<p>A list of summary information about the detectors (instances).</p>"""
    next_token: NotRequired["capo_iot_events_data.types.next_token.NextToken"]
    """<p>The token that you can use to return the next set of results, or <code>null</code> if there are no more results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDetectorsResponse:
    out: ListDetectorsResponse = {}  # type: ignore[typeddict-item]
    if data.get("detectorSummaries") is not None:
        import capo_iot_events_data.types.detector_summaries

        out["detector_summaries"] = (
            capo_iot_events_data.types.detector_summaries._deserialize_json(
                data["detectorSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
