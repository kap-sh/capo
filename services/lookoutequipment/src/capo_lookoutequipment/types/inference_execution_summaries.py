"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#InferenceExecutionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lookoutequipment.types.inference_execution_summary

InferenceExecutionSummaries: TypeAlias = list[
    "capo_lookoutequipment.types.inference_execution_summary.InferenceExecutionSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> InferenceExecutionSummaries:
    import capo_lookoutequipment.types.inference_execution_summary

    out: InferenceExecutionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lookoutequipment.types.inference_execution_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
