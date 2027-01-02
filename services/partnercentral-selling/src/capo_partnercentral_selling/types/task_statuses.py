"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#TaskStatuses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.task_status

TaskStatuses: TypeAlias = list[
    "capo_partnercentral_selling.types.task_status.TaskStatus"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TaskStatuses) -> list:
    import capo_partnercentral_selling.types.task_status

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_selling.types.task_status._serialize_aws_json_1_0(item)
        )
    return out
