"""Generated from Smithy shape ``com.amazonaws.resiliencehub#RecommendationTemplateList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.recommendation_template

RecommendationTemplateList: TypeAlias = list[
    "capo_resiliencehub.types.recommendation_template.RecommendationTemplate"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecommendationTemplateList:
    import capo_resiliencehub.types.recommendation_template

    out: RecommendationTemplateList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resiliencehub.types.recommendation_template._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: RecommendationTemplateList) -> list[Any]:
    import capo_resiliencehub.types.recommendation_template

    return [
        capo_resiliencehub.types.recommendation_template._redact_sensitive(item)
        for item in value
    ]
