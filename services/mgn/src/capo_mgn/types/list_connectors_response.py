"""Generated from Smithy shape ``com.amazonaws.mgn#ListConnectorsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.connectors_list
    import capo_mgn.types.pagination_token


class ListConnectorsResponse(TypedDict, closed=True):
    items: NotRequired["capo_mgn.types.connectors_list.ConnectorsList"]
    """<p>List connectors response items.</p>"""
    next_token: NotRequired["capo_mgn.types.pagination_token.PaginationToken"]
    """<p>List connectors response next token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConnectorsResponse:
    out: ListConnectorsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_mgn.types.connectors_list

        out["items"] = capo_mgn.types.connectors_list._deserialize_json(data["items"])
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: ListConnectorsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "items" in value:
        import capo_mgn.types.connectors_list

        out["items"] = capo_mgn.types.connectors_list._redact_sensitive(value["items"])
    return out
