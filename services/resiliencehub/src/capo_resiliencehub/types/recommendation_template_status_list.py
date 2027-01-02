"""Generated from Smithy shape ``com.amazonaws.resiliencehub#RecommendationTemplateStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.recommendation_template_status

RecommendationTemplateStatusList: TypeAlias = list[
    "capo_resiliencehub.types.recommendation_template_status.RecommendationTemplateStatus"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RecommendationTemplateStatusList) -> list:
    import capo_resiliencehub.types.recommendation_template_status

    out: list = []
    for item in value:
        out.append(
            capo_resiliencehub.types.recommendation_template_status._serialize_json(
                item
            )
        )
    return out
