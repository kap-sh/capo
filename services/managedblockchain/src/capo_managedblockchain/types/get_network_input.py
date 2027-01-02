"""Generated from Smithy shape ``com.amazonaws.managedblockchain#GetNetworkInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.resource_id_string


class GetNetworkInput(TypedDict, closed=True):
    network_id: "capo_managedblockchain.types.resource_id_string.ResourceIdString"
    """<p>The unique identifier of the network to get information about.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetNetworkInput) -> dict:
    out: dict = {}
    return out
