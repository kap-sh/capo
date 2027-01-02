"""Generated from Smithy shape ``com.amazonaws.managedblockchain#CreateNetworkOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.resource_id_string


class CreateNetworkOutput(TypedDict, closed=True):
    network_id: NotRequired[
        "capo_managedblockchain.types.resource_id_string.ResourceIdString"
    ]
    """<p>The unique identifier for the network.</p>"""
    member_id: NotRequired[
        "capo_managedblockchain.types.resource_id_string.ResourceIdString"
    ]
    """<p>The unique identifier for the first member within the network.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateNetworkOutput:
    out: CreateNetworkOutput = {}  # type: ignore[typeddict-item]
    if data.get("NetworkId") is not None:
        out["network_id"] = data["NetworkId"]
    if data.get("MemberId") is not None:
        out["member_id"] = data["MemberId"]
    return out
