"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListAlgorithmsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.algorithm_summary_list
    import capo_sagemaker.types.next_token


class ListAlgorithmsOutput(TypedDict, closed=True):
    algorithm_summary_list: NotRequired[
        "capo_sagemaker.types.algorithm_summary_list.AlgorithmSummaryList"
    ]
    """<p>&gt;An array of <code>AlgorithmSummary</code> objects, each of which lists an algorithm.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, SageMaker returns this token. To retrieve the next set of algorithms, use it in the subsequent request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListAlgorithmsOutput:
    out: ListAlgorithmsOutput = {}  # type: ignore[typeddict-item]
    if data.get("AlgorithmSummaryList") is not None:
        import capo_sagemaker.types.algorithm_summary_list

        out["algorithm_summary_list"] = (
            capo_sagemaker.types.algorithm_summary_list._deserialize_aws_json_1_1(
                data["AlgorithmSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
