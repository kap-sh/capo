"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#ModelSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lookoutequipment.types.model_summary

ModelSummaries: TypeAlias = list[
    "capo_lookoutequipment.types.model_summary.ModelSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ModelSummaries:
    import capo_lookoutequipment.types.model_summary

    out: ModelSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lookoutequipment.types.model_summary._deserialize_aws_json_1_0(item)
        )
    return out
