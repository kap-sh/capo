"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#AnalyzersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.analyzer_summary

AnalyzersList: TypeAlias = list[
    "capo_accessanalyzer.types.analyzer_summary.AnalyzerSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnalyzersList:
    import capo_accessanalyzer.types.analyzer_summary

    out: AnalyzersList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_accessanalyzer.types.analyzer_summary._deserialize_json(item))
    return out
