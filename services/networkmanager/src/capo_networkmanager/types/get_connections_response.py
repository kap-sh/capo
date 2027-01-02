"""Generated from Smithy shape ``com.amazonaws.networkmanager#GetConnectionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.connection_list
    import capo_networkmanager.types.next_token


class GetConnectionsResponse(TypedDict, closed=True):
    connections: NotRequired["capo_networkmanager.types.connection_list.ConnectionList"]
    """<p>Information about the connections.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token to use for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetConnectionsResponse:
    out: GetConnectionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Connections") is not None:
        import capo_networkmanager.types.connection_list

        out["connections"] = (
            capo_networkmanager.types.connection_list._deserialize_json(
                data["Connections"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
