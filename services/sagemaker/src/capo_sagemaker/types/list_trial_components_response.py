"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListTrialComponentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.trial_component_summaries


class ListTrialComponentsResponse(TypedDict, closed=True):
    trial_component_summaries: NotRequired[
        "capo_sagemaker.types.trial_component_summaries.TrialComponentSummaries"
    ]
    """<p>A list of the summaries of your trial components.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>A token for getting the next set of components, if there are any.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTrialComponentsResponse:
    out: ListTrialComponentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("TrialComponentSummaries") is not None:
        import capo_sagemaker.types.trial_component_summaries

        out["trial_component_summaries"] = (
            capo_sagemaker.types.trial_component_summaries._deserialize_aws_json_1_1(
                data["TrialComponentSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
