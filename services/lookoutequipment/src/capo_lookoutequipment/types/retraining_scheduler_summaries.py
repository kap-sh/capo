"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#RetrainingSchedulerSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lookoutequipment.types.retraining_scheduler_summary

RetrainingSchedulerSummaries: TypeAlias = list[
    "capo_lookoutequipment.types.retraining_scheduler_summary.RetrainingSchedulerSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RetrainingSchedulerSummaries:
    import capo_lookoutequipment.types.retraining_scheduler_summary

    out: RetrainingSchedulerSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lookoutequipment.types.retraining_scheduler_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
