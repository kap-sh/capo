"""Generated from Smithy shape ``com.amazonaws.mediatailor#ListChannelsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__list_of_channel
    import capo_mediatailor.types.__string


class ListChannelsResponse(TypedDict, closed=True):
    items: NotRequired["capo_mediatailor.types.__list_of_channel.__listOfChannel"]
    """<p>A list of channels that are associated with this account.</p>"""
    next_token: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>Pagination token returned by the list request when results exceed the maximum allowed. Use the token to fetch the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListChannelsResponse:
    out: ListChannelsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_mediatailor.types.__list_of_channel

        out["items"] = capo_mediatailor.types.__list_of_channel._deserialize_json(
            data["Items"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
