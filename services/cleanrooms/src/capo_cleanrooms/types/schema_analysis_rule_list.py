"""Generated from Smithy shape ``com.amazonaws.cleanrooms#SchemaAnalysisRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.analysis_rule

SchemaAnalysisRuleList: TypeAlias = list[
    "capo_cleanrooms.types.analysis_rule.AnalysisRule"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SchemaAnalysisRuleList:
    import capo_cleanrooms.types.analysis_rule

    out: SchemaAnalysisRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanrooms.types.analysis_rule._deserialize_json(item))
    return out
