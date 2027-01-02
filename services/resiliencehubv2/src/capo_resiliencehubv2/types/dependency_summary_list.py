"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#DependencySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.dependency_summary

DependencySummaryList: TypeAlias = list[
    "capo_resiliencehubv2.types.dependency_summary.DependencySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DependencySummaryList:
    import capo_resiliencehubv2.types.dependency_summary

    out: DependencySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resiliencehubv2.types.dependency_summary._deserialize_json(item)
        )
    return out
