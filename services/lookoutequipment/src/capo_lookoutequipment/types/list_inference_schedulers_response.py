"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#ListInferenceSchedulersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.inference_scheduler_summaries
    import capo_lookoutequipment.types.next_token


class ListInferenceSchedulersResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_lookoutequipment.types.next_token.NextToken"]
    """<p> An opaque pagination token indicating where to continue the listing of inference schedulers. </p>"""
    inference_scheduler_summaries: NotRequired[
        "capo_lookoutequipment.types.inference_scheduler_summaries.InferenceSchedulerSummaries"
    ]
    """<p>Provides information about the specified inference scheduler, including data upload frequency, model name and ARN, and status. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListInferenceSchedulersResponse:
    out: ListInferenceSchedulersResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("InferenceSchedulerSummaries") is not None:
        import capo_lookoutequipment.types.inference_scheduler_summaries

        out["inference_scheduler_summaries"] = (
            capo_lookoutequipment.types.inference_scheduler_summaries._deserialize_aws_json_1_0(
                data["InferenceSchedulerSummaries"]
            )
        )
    return out
