"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#ListBusinessPlanSubmissionTasksResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_submission_task_list
    import capo_partnercentral_account.types.next_token


class ListBusinessPlanSubmissionTasksResponse(TypedDict, closed=True):
    tasks: "capo_partnercentral_account.types.business_plan_submission_task_list.BusinessPlanSubmissionTaskList"
    """<p>The submission tasks of the plan, newest first. The list is empty if the plan has never been submitted.</p>"""
    next_token: NotRequired["capo_partnercentral_account.types.next_token.NextToken"]
    """<p>The token for the next page of results. The response doesn't include this field when there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListBusinessPlanSubmissionTasksResponse:
    out: ListBusinessPlanSubmissionTasksResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tasks") is not None:
        import capo_partnercentral_account.types.business_plan_submission_task_list

        out["tasks"] = (
            capo_partnercentral_account.types.business_plan_submission_task_list._deserialize_aws_json_1_0(
                data["Tasks"]
            )
        )
    else:
        out["tasks"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
