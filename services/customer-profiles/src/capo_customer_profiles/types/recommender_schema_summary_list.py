"""Generated from Smithy shape ``com.amazonaws.customerprofiles#RecommenderSchemaSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.recommender_schema_summary

RecommenderSchemaSummaryList: TypeAlias = list[
    "capo_customer_profiles.types.recommender_schema_summary.RecommenderSchemaSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecommenderSchemaSummaryList:
    import capo_customer_profiles.types.recommender_schema_summary

    out: RecommenderSchemaSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.recommender_schema_summary._deserialize_json(
                item
            )
        )
    return out
