"""Generated from Smithy shape ``com.amazonaws.cloudtrail#ListEventDataStoresResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.event_data_stores
    import capo_cloudtrail.types.pagination_token


class ListEventDataStoresResponse(TypedDict, closed=True):
    event_data_stores: NotRequired[
        "capo_cloudtrail.types.event_data_stores.EventDataStores"
    ]
    """<p>Contains information about event data stores in the account, in the current Region.</p>"""
    next_token: NotRequired["capo_cloudtrail.types.pagination_token.PaginationToken"]
    """<p>A token you can use to get the next page of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListEventDataStoresResponse:
    out: ListEventDataStoresResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventDataStores") is not None:
        import capo_cloudtrail.types.event_data_stores

        out["event_data_stores"] = (
            capo_cloudtrail.types.event_data_stores._deserialize_aws_json_1_1(
                data["EventDataStores"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
