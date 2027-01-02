"""Generated from Smithy shape ``com.amazonaws.greengrass#ListSubscriptionDefinitionVersionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class ListSubscriptionDefinitionVersionsRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_greengrass.types.__string.__string"]
    """The maximum number of results to be returned per request."""
    next_token: NotRequired["capo_greengrass.types.__string.__string"]
    """The token for the next set of results, or ''null'' if there are no additional results."""
    subscription_definition_id: "capo_greengrass.types.__string.__string"
    """The ID of the subscription definition."""


# --- restJson1 ser/de ---
def _serialize_json(value: ListSubscriptionDefinitionVersionsRequest) -> dict:
    out: dict = {}
    return out
