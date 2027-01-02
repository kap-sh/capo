"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#AnalyzedResourcesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.analyzed_resource_summary

AnalyzedResourcesList: TypeAlias = list[
    "capo_accessanalyzer.types.analyzed_resource_summary.AnalyzedResourceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnalyzedResourcesList:
    import capo_accessanalyzer.types.analyzed_resource_summary

    out: AnalyzedResourcesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_accessanalyzer.types.analyzed_resource_summary._deserialize_json(item)
        )
    return out
