"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#InferenceSchedulerSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lookoutequipment.types.inference_scheduler_summary

InferenceSchedulerSummaries: TypeAlias = list[
    "capo_lookoutequipment.types.inference_scheduler_summary.InferenceSchedulerSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> InferenceSchedulerSummaries:
    import capo_lookoutequipment.types.inference_scheduler_summary

    out: InferenceSchedulerSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lookoutequipment.types.inference_scheduler_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
