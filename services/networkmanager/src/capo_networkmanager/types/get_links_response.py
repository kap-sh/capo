"""Generated from Smithy shape ``com.amazonaws.networkmanager#GetLinksResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.link_list
    import capo_networkmanager.types.next_token


class GetLinksResponse(TypedDict, closed=True):
    links: NotRequired["capo_networkmanager.types.link_list.LinkList"]
    """<p>The links.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetLinksResponse:
    out: GetLinksResponse = {}  # type: ignore[typeddict-item]
    if data.get("Links") is not None:
        import capo_networkmanager.types.link_list

        out["links"] = capo_networkmanager.types.link_list._deserialize_json(
            data["Links"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
