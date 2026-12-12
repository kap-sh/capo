"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#StartBusinessPlanAttachmentImportTaskResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_arn
    import capo_partnercentral_account.types.business_plan_attachment_import_task_id
    import capo_partnercentral_account.types.business_plan_attachment_import_task_status
    import capo_partnercentral_account.types.business_plan_error_detail_list
    import capo_partnercentral_account.types.business_plan_id
    import capo_partnercentral_account.types.business_plan_item_id
    import capo_partnercentral_account.types.catalog
    import capo_partnercentral_account.types.date_time
    import capo_partnercentral_account.types.file_name


class StartBusinessPlanAttachmentImportTaskResponse(TypedDict, closed=True):
    id: "capo_partnercentral_account.types.business_plan_id.BusinessPlanId"
    """<p>The ID of the business plan to attach the file to. The task's own ID is <code>TaskId</code>.</p>"""
    arn: "capo_partnercentral_account.types.business_plan_arn.BusinessPlanArn"
    """<p>The Amazon Resource Name (ARN) of the business plan. Tasks don't have ARNs.</p>"""
    catalog: "capo_partnercentral_account.types.catalog.Catalog"
    """<p>The catalog of the business plan: <code>AWS</code> for production or <code>Sandbox</code> for testing.</p>"""
    task_id: "capo_partnercentral_account.types.business_plan_attachment_import_task_id.BusinessPlanAttachmentImportTaskId"
    """<p>The ID of the attachment import task.</p>"""
    status: "capo_partnercentral_account.types.business_plan_attachment_import_task_status.BusinessPlanAttachmentImportTaskStatus"
    """<p>The status of the attachment import task. An import task has one of the following statuses:</p> <ul> <li> <p> <code>IN_PROGRESS</code> - The file isn't attached yet.</p> </li> <li> <p> <code>SUCCEEDED</code> - The file passed the malware and file type checks and is attached.</p> </li> <li> <p> <code>FAILED</code> - AWS Partner Central rejected the file, couldn't read it, or couldn't finish checking it in time. <code>ErrorDetailList</code> gives each reason. To try again, start a new attachment import task.</p> </li> <li> <p> <code>CANCELED</code> - Attachment import tasks don't use this status.</p> </li> </ul>"""
    file_name: "capo_partnercentral_account.types.file_name.FileName"
    """<p>The file name of the attachment, taken from the last segment of the <code>FileUrl</code> path.</p>"""
    plan_item_id: NotRequired[
        "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
    ]
    """<p>The ID of the business plan item that the attachment relates to. The response includes this field only if you provided one when you started the task.</p>"""
    started_at: "capo_partnercentral_account.types.date_time.DateTime"
    """<p>The date and time when the task started, in ISO 8601 format (UTC).</p>"""
    ended_at: NotRequired["capo_partnercentral_account.types.date_time.DateTime"]
    """<p>The date and time when the task finished, in ISO 8601 format (UTC). The response doesn't include this field while the task is <code>IN_PROGRESS</code>.</p>"""
    error_detail_list: NotRequired[
        "capo_partnercentral_account.types.business_plan_error_detail_list.BusinessPlanErrorDetailList"
    ]
    """<p>The reasons that the task failed. The response includes this field only when <code>Status</code> is <code>FAILED</code>.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(
    value: StartBusinessPlanAttachmentImportTaskResponse,
) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Arn"] = value["arn"]
    out["Catalog"] = value["catalog"]
    out["TaskId"] = value["task_id"]
    import capo_partnercentral_account.types.business_plan_attachment_import_task_status

    out["Status"] = (
        capo_partnercentral_account.types.business_plan_attachment_import_task_status.serialize_aws_json_1_0(
            value["status"]
        )
    )
    out["FileName"] = value["file_name"]
    if "plan_item_id" in value:
        out["PlanItemId"] = value["plan_item_id"]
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


def deserialize_aws_json_1_0(
    data: dict,
) -> StartBusinessPlanAttachmentImportTaskResponse:
    out: StartBusinessPlanAttachmentImportTaskResponse = {}  # type: ignore[typeddict-item]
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
        import capo_partnercentral_account.types.business_plan_attachment_import_task_status

        out["status"] = (
            capo_partnercentral_account.types.business_plan_attachment_import_task_status.deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_partnercentral_account.types.business_plan_attachment_import_task_status.BusinessPlanAttachmentImportTaskStatus",
            "",
        )
    if data.get("FileName") is not None:
        out["file_name"] = data["FileName"]
    else:
        out["file_name"] = ""
    if data.get("PlanItemId") is not None:
        out["plan_item_id"] = data["PlanItemId"]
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
