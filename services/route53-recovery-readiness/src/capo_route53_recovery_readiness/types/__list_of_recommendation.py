"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#__listOfRecommendation``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.recommendation

__listOfRecommendation: TypeAlias = list[
    "capo_route53_recovery_readiness.types.recommendation.Recommendation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfRecommendation:
    import capo_route53_recovery_readiness.types.recommendation

    out: __listOfRecommendation = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53_recovery_readiness.types.recommendation._deserialize_json(item)
        )
    return out
