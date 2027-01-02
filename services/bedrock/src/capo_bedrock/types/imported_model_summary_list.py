"""Generated from Smithy shape ``com.amazonaws.bedrock#ImportedModelSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.imported_model_summary

ImportedModelSummaryList: TypeAlias = list[
    "capo_bedrock.types.imported_model_summary.ImportedModelSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ImportedModelSummaryList:
    import capo_bedrock.types.imported_model_summary

    out: ImportedModelSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock.types.imported_model_summary._deserialize_json(item))
    return out
