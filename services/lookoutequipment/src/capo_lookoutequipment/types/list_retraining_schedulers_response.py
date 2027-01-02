"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#ListRetrainingSchedulersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.next_token
    import capo_lookoutequipment.types.retraining_scheduler_summaries


class ListRetrainingSchedulersResponse(TypedDict, closed=True):
    retraining_scheduler_summaries: NotRequired[
        "capo_lookoutequipment.types.retraining_scheduler_summaries.RetrainingSchedulerSummaries"
    ]
    """<p>Provides information on the specified retraining scheduler, including the model name, model ARN, status, and start date. </p>"""
    next_token: NotRequired["capo_lookoutequipment.types.next_token.NextToken"]
    """<p>If the number of results exceeds the maximum, this pagination token is returned. Use this token in the request to show the next page of retraining schedulers.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListRetrainingSchedulersResponse:
    out: ListRetrainingSchedulersResponse = {}  # type: ignore[typeddict-item]
    if data.get("RetrainingSchedulerSummaries") is not None:
        import capo_lookoutequipment.types.retraining_scheduler_summaries

        out["retraining_scheduler_summaries"] = (
            capo_lookoutequipment.types.retraining_scheduler_summaries._deserialize_aws_json_1_0(
                data["RetrainingSchedulerSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
