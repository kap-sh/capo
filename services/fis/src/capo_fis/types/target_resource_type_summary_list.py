"""Generated from Smithy shape ``com.amazonaws.fis#TargetResourceTypeSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.target_resource_type_summary

TargetResourceTypeSummaryList: TypeAlias = list[
    "capo_fis.types.target_resource_type_summary.TargetResourceTypeSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TargetResourceTypeSummaryList:
    import capo_fis.types.target_resource_type_summary

    out: TargetResourceTypeSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fis.types.target_resource_type_summary._deserialize_json(item))
    return out
