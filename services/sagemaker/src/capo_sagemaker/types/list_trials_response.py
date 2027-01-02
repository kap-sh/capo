"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListTrialsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.trial_summaries


class ListTrialsResponse(TypedDict, closed=True):
    trial_summaries: NotRequired["capo_sagemaker.types.trial_summaries.TrialSummaries"]
    """<p>A list of the summaries of your trials.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>A token for getting the next set of trials, if there are any.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTrialsResponse:
    out: ListTrialsResponse = {}  # type: ignore[typeddict-item]
    if data.get("TrialSummaries") is not None:
        import capo_sagemaker.types.trial_summaries

        out["trial_summaries"] = (
            capo_sagemaker.types.trial_summaries._deserialize_aws_json_1_1(
                data["TrialSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
