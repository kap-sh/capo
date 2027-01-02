"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#ListInferenceExecutionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.inference_execution_summaries
    import capo_lookoutequipment.types.next_token


class ListInferenceExecutionsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_lookoutequipment.types.next_token.NextToken"]
    """<p> An opaque pagination token indicating where to continue the listing of inference executions. </p>"""
    inference_execution_summaries: NotRequired[
        "capo_lookoutequipment.types.inference_execution_summaries.InferenceExecutionSummaries"
    ]
    """<p>Provides an array of information about the individual inference executions returned from the <code>ListInferenceExecutions</code> operation, including model used, inference scheduler, data configuration, and so on. </p> <note> <p>If you don't supply the <code>InferenceSchedulerName</code> request parameter, or if you supply the name of an inference scheduler that doesn't exist, <code>ListInferenceExecutions</code> returns an empty array in <code>InferenceExecutionSummaries</code>.</p> </note>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListInferenceExecutionsResponse:
    out: ListInferenceExecutionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("InferenceExecutionSummaries") is not None:
        import capo_lookoutequipment.types.inference_execution_summaries

        out["inference_execution_summaries"] = (
            capo_lookoutequipment.types.inference_execution_summaries._deserialize_aws_json_1_0(
                data["InferenceExecutionSummaries"]
            )
        )
    return out
