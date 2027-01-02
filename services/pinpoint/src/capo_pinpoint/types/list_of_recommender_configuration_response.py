"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListOfRecommenderConfigurationResponse``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.recommender_configuration_response

ListOfRecommenderConfigurationResponse: TypeAlias = list[
    "capo_pinpoint.types.recommender_configuration_response.RecommenderConfigurationResponse"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfRecommenderConfigurationResponse:
    import capo_pinpoint.types.recommender_configuration_response

    out: ListOfRecommenderConfigurationResponse = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pinpoint.types.recommender_configuration_response._deserialize_json(
                item
            )
        )
    return out
