"""Generated from Smithy shape ``com.amazonaws.trustedadvisor#AccountRecommendationLifecycleSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_trustedadvisor.types.account_recommendation_lifecycle_summary

AccountRecommendationLifecycleSummaryList: TypeAlias = list[
    "capo_trustedadvisor.types.account_recommendation_lifecycle_summary.AccountRecommendationLifecycleSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AccountRecommendationLifecycleSummaryList:
    import capo_trustedadvisor.types.account_recommendation_lifecycle_summary

    out: AccountRecommendationLifecycleSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_trustedadvisor.types.account_recommendation_lifecycle_summary._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: AccountRecommendationLifecycleSummaryList) -> list[Any]:
    import capo_trustedadvisor.types.account_recommendation_lifecycle_summary

    return [
        capo_trustedadvisor.types.account_recommendation_lifecycle_summary._redact_sensitive(
            item
        )
        for item in value
    ]
