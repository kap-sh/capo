"""Generated from Smithy shape ``com.amazonaws.customerprofiles#RecommenderFilters``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.recommender_filter

RecommenderFilters: TypeAlias = list[
    "capo_customer_profiles.types.recommender_filter.RecommenderFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RecommenderFilters) -> list:
    import capo_customer_profiles.types.recommender_filter

    out: list = []
    for item in value:
        out.append(
            capo_customer_profiles.types.recommender_filter._serialize_json(item)
        )
    return out


def _redact_sensitive(value: RecommenderFilters) -> list[Any]:
    import capo_customer_profiles.types.recommender_filter

    return [
        capo_customer_profiles.types.recommender_filter._redact_sensitive(item)
        for item in value
    ]
