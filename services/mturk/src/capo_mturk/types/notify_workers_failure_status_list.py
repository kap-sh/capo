"""Generated from Smithy shape ``com.amazonaws.mturk#NotifyWorkersFailureStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mturk.types.notify_workers_failure_status

NotifyWorkersFailureStatusList: TypeAlias = list[
    "capo_mturk.types.notify_workers_failure_status.NotifyWorkersFailureStatus"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> NotifyWorkersFailureStatusList:
    import capo_mturk.types.notify_workers_failure_status

    out: NotifyWorkersFailureStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mturk.types.notify_workers_failure_status._deserialize_aws_json_1_1(
                item
            )
        )
    return out
