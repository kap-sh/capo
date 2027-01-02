"""Generated from Smithy shape ``com.amazonaws.bcmrecommendedactions#RecommendedActions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_recommended_actions.types.recommended_action

RecommendedActions: TypeAlias = list[
    "capo_bcm_recommended_actions.types.recommended_action.RecommendedAction"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RecommendedActions:
    import capo_bcm_recommended_actions.types.recommended_action

    out: RecommendedActions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_recommended_actions.types.recommended_action._deserialize_aws_json_1_0(
                item
            )
        )
    return out
