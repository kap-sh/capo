"""Generated from Smithy shape ``com.amazonaws.appmonetization#GetSubscriptionHistoryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.max_results
    import capo_appmonetization.types.next_token
    import capo_appmonetization.types.request_scope
    import capo_appmonetization.types.timestamp
    import capo_appmonetization.types.user_id


class GetSubscriptionHistoryRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app."""
    user_id: "capo_appmonetization.types.user_id.UserId"
    """An opaque identifier that you assign to an end user. Do not include personally identifiable or otherwise sensitive data in this value."""
    effective_after: NotRequired["capo_appmonetization.types.timestamp.Timestamp"]
    """Returns records whose effectiveDate is at or after this instant (inclusive)."""
    effective_before: NotRequired["capo_appmonetization.types.timestamp.Timestamp"]
    """Returns records whose effectiveDate is before this instant (exclusive)."""
    max_results: NotRequired["capo_appmonetization.types.max_results.MaxResults"]
    """The maximum number of items to return in a single page."""
    next_token: NotRequired["capo_appmonetization.types.next_token.NextToken"]
    """An opaque pagination token. Pass the value returned in a response back on the next request to retrieve the following page; absent when there are no more results."""
    scope: "capo_appmonetization.types.request_scope.RequestScope"
    """Required. The environment: live or sandbox."""


# --- restJson1 ser/de ---
def serialize_json(value: GetSubscriptionHistoryRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetSubscriptionHistoryRequest:
    out: GetSubscriptionHistoryRequest = {}  # type: ignore[typeddict-item]
    return out
