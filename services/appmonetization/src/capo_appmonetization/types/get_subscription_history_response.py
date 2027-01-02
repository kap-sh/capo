"""Generated from Smithy shape ``com.amazonaws.appmonetization#GetSubscriptionHistoryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.next_token
    import capo_appmonetization.types.subscription_record_list


class GetSubscriptionHistoryResponse(TypedDict, closed=True):
    items: "capo_appmonetization.types.subscription_record_list.SubscriptionRecordList"
    """The page of historical subscription records for the user."""
    next_token: NotRequired["capo_appmonetization.types.next_token.NextToken"]
    """An opaque pagination token. Pass the value returned in a response back on the next request to retrieve the following page; absent when there are no more results."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSubscriptionHistoryResponse:
    out: GetSubscriptionHistoryResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_appmonetization.types.subscription_record_list

        out["items"] = (
            capo_appmonetization.types.subscription_record_list._deserialize_json(
                data["items"]
            )
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
