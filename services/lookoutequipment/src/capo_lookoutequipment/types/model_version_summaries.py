"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#ModelVersionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lookoutequipment.types.model_version_summary

ModelVersionSummaries: TypeAlias = list[
    "capo_lookoutequipment.types.model_version_summary.ModelVersionSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ModelVersionSummaries:
    import capo_lookoutequipment.types.model_version_summary

    out: ModelVersionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lookoutequipment.types.model_version_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
