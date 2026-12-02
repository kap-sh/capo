"""Generated from Smithy shape ``com.amazonaws.appmonetization#ListSubscriptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.max_results
    import capo_appmonetization.types.next_token
    import capo_appmonetization.types.request_scope


class ListSubscriptionsRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app."""
    max_results: NotRequired["capo_appmonetization.types.max_results.MaxResults"]
    """The maximum number of items to return in a single page."""
    next_token: NotRequired["capo_appmonetization.types.next_token.NextToken"]
    """An opaque pagination token. Pass the value returned in a response back on the next request to retrieve the following page; absent when there are no more results."""
    scope: "capo_appmonetization.types.request_scope.RequestScope"
    """Required. The environment: live or sandbox."""


# --- restJson1 ser/de ---
def serialize_json(value: ListSubscriptionsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListSubscriptionsRequest:
    out: ListSubscriptionsRequest = {}  # type: ignore[typeddict-item]
    return out
