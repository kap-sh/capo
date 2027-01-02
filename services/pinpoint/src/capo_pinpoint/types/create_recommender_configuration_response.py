"""Generated from Smithy shape ``com.amazonaws.pinpoint#CreateRecommenderConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.recommender_configuration_response


class CreateRecommenderConfigurationResponse(TypedDict, closed=True):
    recommender_configuration_response: NotRequired[
        "capo_pinpoint.types.recommender_configuration_response.RecommenderConfigurationResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateRecommenderConfigurationResponse:
    out: CreateRecommenderConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("RecommenderConfigurationResponse") is not None:
        import capo_pinpoint.types.recommender_configuration_response

        out["recommender_configuration_response"] = (
            capo_pinpoint.types.recommender_configuration_response._deserialize_json(
                data["RecommenderConfigurationResponse"]
            )
        )
    return out
