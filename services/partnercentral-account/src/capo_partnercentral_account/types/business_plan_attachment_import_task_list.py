"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#BusinessPlanAttachmentImportTaskList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_attachment_import_task

BusinessPlanAttachmentImportTaskList: TypeAlias = list[
    "capo_partnercentral_account.types.business_plan_attachment_import_task.BusinessPlanAttachmentImportTask"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BusinessPlanAttachmentImportTaskList:
    import capo_partnercentral_account.types.business_plan_attachment_import_task

    out: BusinessPlanAttachmentImportTaskList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_account.types.business_plan_attachment_import_task._deserialize_aws_json_1_0(
                item
            )
        )
    return out
