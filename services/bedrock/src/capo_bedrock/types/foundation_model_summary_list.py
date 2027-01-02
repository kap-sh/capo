"""Generated from Smithy shape ``com.amazonaws.bedrock#FoundationModelSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.foundation_model_summary

FoundationModelSummaryList: TypeAlias = list[
    "capo_bedrock.types.foundation_model_summary.FoundationModelSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FoundationModelSummaryList:
    import capo_bedrock.types.foundation_model_summary

    out: FoundationModelSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock.types.foundation_model_summary._deserialize_json(item))
    return out
