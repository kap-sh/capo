"""Generated from Smithy shape ``com.amazonaws.networkmanager#DeleteNetworkScopeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.network_scope_id


class DeleteNetworkScopeRequest(TypedDict, closed=True):
    network_scope_id: "capo_networkmanager.types.network_scope_id.NetworkScopeId"
    """<p>The ID of the network scope to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteNetworkScopeRequest) -> dict:
    out: dict = {}
    return out
