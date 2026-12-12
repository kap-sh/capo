"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#BusinessPlanSubmissionTaskList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_submission_task

BusinessPlanSubmissionTaskList: TypeAlias = list[
    "capo_partnercentral_account.types.business_plan_submission_task.BusinessPlanSubmissionTask"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: BusinessPlanSubmissionTaskList) -> list:
    import capo_partnercentral_account.types.business_plan_submission_task

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_account.types.business_plan_submission_task.serialize_aws_json_1_0(
                item
            )
        )
    return out


def deserialize_aws_json_1_0(data: list) -> BusinessPlanSubmissionTaskList:
    import capo_partnercentral_account.types.business_plan_submission_task

    out: BusinessPlanSubmissionTaskList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_account.types.business_plan_submission_task.deserialize_aws_json_1_0(
                item
            )
        )
    return out
