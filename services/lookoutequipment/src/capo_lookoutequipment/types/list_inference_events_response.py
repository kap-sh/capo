"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#ListInferenceEventsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.inference_event_summaries
    import capo_lookoutequipment.types.next_token


class ListInferenceEventsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_lookoutequipment.types.next_token.NextToken"]
    """<p>An opaque pagination token indicating where to continue the listing of inference executions. </p>"""
    inference_event_summaries: NotRequired[
        "capo_lookoutequipment.types.inference_event_summaries.InferenceEventSummaries"
    ]
    """<p>Provides an array of information about the individual inference events returned from the <code>ListInferenceEvents</code> operation, including scheduler used, event start time, event end time, diagnostics, and so on. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListInferenceEventsResponse:
    out: ListInferenceEventsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("InferenceEventSummaries") is not None:
        import capo_lookoutequipment.types.inference_event_summaries

        out["inference_event_summaries"] = (
            capo_lookoutequipment.types.inference_event_summaries._deserialize_aws_json_1_0(
                data["InferenceEventSummaries"]
            )
        )
    return out
