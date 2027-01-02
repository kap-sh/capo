"""Generated from Smithy shape ``com.amazonaws.sesv2#ListRecommendationsFilter``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.list_recommendation_filter_value
    import capo_sesv2.types.list_recommendations_filter_key

ListRecommendationsFilter: TypeAlias = dict[
    "capo_sesv2.types.list_recommendations_filter_key.ListRecommendationsFilterKey",
    "capo_sesv2.types.list_recommendation_filter_value.ListRecommendationFilterValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ListRecommendationsFilter) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_sesv2.types.list_recommendations_filter_key

        out[capo_sesv2.types.list_recommendations_filter_key._serialize_json(key)] = (
            value
        )
    return out
