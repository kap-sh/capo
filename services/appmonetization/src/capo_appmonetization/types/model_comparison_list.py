"""Generated from Smithy shape ``com.amazonaws.appmonetization#ModelComparisonList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.model_comparison

ModelComparisonList: TypeAlias = list[
    "capo_appmonetization.types.model_comparison.ModelComparison"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ModelComparisonList:
    import capo_appmonetization.types.model_comparison

    out: ModelComparisonList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appmonetization.types.model_comparison._deserialize_json(item))
    return out
