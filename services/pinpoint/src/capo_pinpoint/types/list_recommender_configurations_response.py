"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListRecommenderConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.list_of_recommender_configuration_response


class ListRecommenderConfigurationsResponse(TypedDict, closed=True):
    item: NotRequired[
        "capo_pinpoint.types.list_of_recommender_configuration_response.ListOfRecommenderConfigurationResponse"
    ]
    """<p>An array of responses, one for each recommender model configuration that's associated with your Amazon Pinpoint account.</p>"""
    next_token: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRecommenderConfigurationsResponse:
    out: ListRecommenderConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Item") is not None:
        import capo_pinpoint.types.list_of_recommender_configuration_response

        out["item"] = (
            capo_pinpoint.types.list_of_recommender_configuration_response._deserialize_json(
                data["Item"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
