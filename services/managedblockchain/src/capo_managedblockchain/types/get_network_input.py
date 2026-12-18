"""Generated from Smithy shape ``com.amazonaws.managedblockchain#GetNetworkInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.resource_id_string


class GetNetworkInput(TypedDict, closed=True):
    network_id: "capo_managedblockchain.types.resource_id_string.ResourceIdString"
    """<p>The unique identifier of the network to get information about.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetNetworkInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetNetworkInput:
    out: GetNetworkInput = {}  # type: ignore[typeddict-item]
    if data.get("NetworkId") is not None:
        out["network_id"] = data["NetworkId"]
    else:
        out["network_id"] = ""
    return out
