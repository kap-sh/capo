"""Generated from Smithy shape ``com.amazonaws.customerprofiles#RecommenderFilterSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.recommender_filter_summary

RecommenderFilterSummaryList: TypeAlias = list[
    "capo_customer_profiles.types.recommender_filter_summary.RecommenderFilterSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecommenderFilterSummaryList:
    import capo_customer_profiles.types.recommender_filter_summary

    out: RecommenderFilterSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.recommender_filter_summary._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: RecommenderFilterSummaryList) -> list[Any]:
    import capo_customer_profiles.types.recommender_filter_summary

    return [
        capo_customer_profiles.types.recommender_filter_summary._redact_sensitive(item)
        for item in value
    ]
