"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#CancelBusinessPlanSubmissionTaskResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_arn
    import capo_partnercentral_account.types.business_plan_error_detail_list
    import capo_partnercentral_account.types.business_plan_id
    import capo_partnercentral_account.types.business_plan_submission_task_id
    import capo_partnercentral_account.types.business_plan_submission_task_status
    import capo_partnercentral_account.types.catalog
    import capo_partnercentral_account.types.date_time


class CancelBusinessPlanSubmissionTaskResponse(TypedDict, closed=True):
    id: "capo_partnercentral_account.types.business_plan_id.BusinessPlanId"
    """<p>The ID of the business plan that the task submitted. The task's own ID is <code>TaskId</code>.</p>"""
    arn: "capo_partnercentral_account.types.business_plan_arn.BusinessPlanArn"
    """<p>The Amazon Resource Name (ARN) of the business plan. Tasks don't have ARNs.</p>"""
    catalog: "capo_partnercentral_account.types.catalog.Catalog"
    """<p>The catalog of the business plan: <code>AWS</code> for production or <code>Sandbox</code> for testing.</p>"""
    task_id: "capo_partnercentral_account.types.business_plan_submission_task_id.BusinessPlanSubmissionTaskId"
    """<p>The ID of the submission task.</p>"""
    status: "capo_partnercentral_account.types.business_plan_submission_task_status.BusinessPlanSubmissionTaskStatus"
    """<p>The status of the submission task, which is separate from the plan's status. A submission task has one of the following statuses:</p> <ul> <li> <p> <code>IN_PROGRESS</code> - AWS is reviewing the plan.</p> </li> <li> <p> <code>SUCCEEDED</code> - AWS approved the plan, and the plan is <code>ACTIVE</code>.</p> </li> <li> <p> <code>FAILED</code> - AWS asked for changes, or AWS Partner Central couldn't process the submission. The plan is back in <code>DRAFT</code> status.</p> </li> <li> <p> <code>CANCELED</code> - <code>CancelBusinessPlanSubmissionTask</code> or <code>CancelBusinessPlan</code> canceled the submission.</p> </li> </ul>"""
    started_at: "capo_partnercentral_account.types.date_time.DateTime"
    """<p>The date and time when the plan was submitted, in ISO 8601 format (UTC).</p>"""
    ended_at: NotRequired["capo_partnercentral_account.types.date_time.DateTime"]
    """<p>The date and time when the task finished, in ISO 8601 format (UTC). The response doesn't include this field while the task is <code>IN_PROGRESS</code>.</p>"""
    error_detail_list: NotRequired[
        "capo_partnercentral_account.types.business_plan_error_detail_list.BusinessPlanErrorDetailList"
    ]
    """<p>The reason that the task failed. The response includes this field only when <code>Status</code> is <code>FAILED</code>. If the reason is <code>REWORK_NEEDED</code>, AWS asked for changes: update the plan and submit it again. If the reason is <code>INTERNAL_PROCESSING_ERROR</code>, AWS Partner Central couldn't process the submission: submit the plan again.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CancelBusinessPlanSubmissionTaskResponse) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Arn"] = value["arn"]
    out["Catalog"] = value["catalog"]
    out["TaskId"] = value["task_id"]
    import capo_partnercentral_account.types.business_plan_submission_task_status

    out["Status"] = (
        capo_partnercentral_account.types.business_plan_submission_task_status.serialize_aws_json_1_0(
            value["status"]
        )
    )
    import capo_partnercentral_account.types.date_time

    out["StartedAt"] = (
        capo_partnercentral_account.types.date_time.serialize_aws_json_1_0(
            value["started_at"]
        )
    )
    if "ended_at" in value:
        import capo_partnercentral_account.types.date_time

        out["EndedAt"] = (
            capo_partnercentral_account.types.date_time.serialize_aws_json_1_0(
                value["ended_at"]
            )
        )
    if "error_detail_list" in value:
        import capo_partnercentral_account.types.business_plan_error_detail_list

        out["ErrorDetailList"] = (
            capo_partnercentral_account.types.business_plan_error_detail_list.serialize_aws_json_1_0(
                value["error_detail_list"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> CancelBusinessPlanSubmissionTaskResponse:
    out: CancelBusinessPlanSubmissionTaskResponse = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("TaskId") is not None:
        out["task_id"] = data["TaskId"]
    else:
        out["task_id"] = ""
    if data.get("Status") is not None:
        import capo_partnercentral_account.types.business_plan_submission_task_status

        out["status"] = (
            capo_partnercentral_account.types.business_plan_submission_task_status.deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_partnercentral_account.types.business_plan_submission_task_status.BusinessPlanSubmissionTaskStatus",
            "",
        )
    if data.get("StartedAt") is not None:
        import capo_partnercentral_account.types.date_time

        out["started_at"] = (
            capo_partnercentral_account.types.date_time.deserialize_aws_json_1_0(
                data["StartedAt"]
            )
        )
    else:
        import datetime

        out["started_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("EndedAt") is not None:
        import capo_partnercentral_account.types.date_time

        out["ended_at"] = (
            capo_partnercentral_account.types.date_time.deserialize_aws_json_1_0(
                data["EndedAt"]
            )
        )
    if data.get("ErrorDetailList") is not None:
        import capo_partnercentral_account.types.business_plan_error_detail_list

        out["error_detail_list"] = (
            capo_partnercentral_account.types.business_plan_error_detail_list.deserialize_aws_json_1_0(
                data["ErrorDetailList"]
            )
        )
    return out
