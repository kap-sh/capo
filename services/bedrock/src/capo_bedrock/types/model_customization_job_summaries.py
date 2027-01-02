"""Generated from Smithy shape ``com.amazonaws.bedrock#ModelCustomizationJobSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.model_customization_job_summary

ModelCustomizationJobSummaries: TypeAlias = list[
    "capo_bedrock.types.model_customization_job_summary.ModelCustomizationJobSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ModelCustomizationJobSummaries:
    import capo_bedrock.types.model_customization_job_summary

    out: ModelCustomizationJobSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock.types.model_customization_job_summary._deserialize_json(item)
        )
    return out
