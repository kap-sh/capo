"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#RecommendedStepList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.recommended_step

RecommendedStepList: TypeAlias = list[
    "capo_accessanalyzer.types.recommended_step.RecommendedStep"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecommendedStepList:
    import capo_accessanalyzer.types.recommended_step

    out: RecommendedStepList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_accessanalyzer.types.recommended_step._deserialize_json(item))
    return out
