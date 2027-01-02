"""Generated from Smithy shape ``com.amazonaws.opensearch#ListDirectQueryDataSourcesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.next_token


class ListDirectQueryDataSourcesRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_opensearch.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def _serialize_json(value: ListDirectQueryDataSourcesRequest) -> dict:
    out: dict = {}
    return out
