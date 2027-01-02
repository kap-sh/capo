"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListExperimentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.experiment_summaries
    import capo_sagemaker.types.next_token


class ListExperimentsResponse(TypedDict, closed=True):
    experiment_summaries: NotRequired[
        "capo_sagemaker.types.experiment_summaries.ExperimentSummaries"
    ]
    """<p>A list of the summaries of your experiments.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>A token for getting the next set of experiments, if there are any.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListExperimentsResponse:
    out: ListExperimentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ExperimentSummaries") is not None:
        import capo_sagemaker.types.experiment_summaries

        out["experiment_summaries"] = (
            capo_sagemaker.types.experiment_summaries._deserialize_aws_json_1_1(
                data["ExperimentSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
