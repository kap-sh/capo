"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetRecommenderConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.list_recommender_configurations_response


class GetRecommenderConfigurationsResponse(TypedDict, closed=True):
    list_recommender_configurations_response: NotRequired[
        "capo_pinpoint.types.list_recommender_configurations_response.ListRecommenderConfigurationsResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetRecommenderConfigurationsResponse:
    out: GetRecommenderConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ListRecommenderConfigurationsResponse") is not None:
        import capo_pinpoint.types.list_recommender_configurations_response

        out["list_recommender_configurations_response"] = (
            capo_pinpoint.types.list_recommender_configurations_response._deserialize_json(
                data["ListRecommenderConfigurationsResponse"]
            )
        )
    return out
