"""Generated from Smithy shape ``com.amazonaws.bedrock#CustomModelSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.custom_model_summary

CustomModelSummaryList: TypeAlias = list[
    "capo_bedrock.types.custom_model_summary.CustomModelSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CustomModelSummaryList:
    import capo_bedrock.types.custom_model_summary

    out: CustomModelSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock.types.custom_model_summary._deserialize_json(item))
    return out
