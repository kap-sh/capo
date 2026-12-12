"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#ListBusinessPlanAttachmentImportTasksResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_attachment_import_task_list
    import capo_partnercentral_account.types.next_token


class ListBusinessPlanAttachmentImportTasksResponse(TypedDict, closed=True):
    tasks: "capo_partnercentral_account.types.business_plan_attachment_import_task_list.BusinessPlanAttachmentImportTaskList"
    """<p>The attachment import tasks of the plan, newest first. The list is empty if the plan has no import tasks.</p>"""
    next_token: NotRequired["capo_partnercentral_account.types.next_token.NextToken"]
    """<p>The token for the next page of results. The response doesn't include this field when there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(
    value: ListBusinessPlanAttachmentImportTasksResponse,
) -> dict:
    out: dict = {}
    import capo_partnercentral_account.types.business_plan_attachment_import_task_list

    out["Tasks"] = (
        capo_partnercentral_account.types.business_plan_attachment_import_task_list.serialize_aws_json_1_0(
            value["tasks"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_0(
    data: dict,
) -> ListBusinessPlanAttachmentImportTasksResponse:
    out: ListBusinessPlanAttachmentImportTasksResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tasks") is not None:
        import capo_partnercentral_account.types.business_plan_attachment_import_task_list

        out["tasks"] = (
            capo_partnercentral_account.types.business_plan_attachment_import_task_list.deserialize_aws_json_1_0(
                data["Tasks"]
            )
        )
    else:
        out["tasks"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
