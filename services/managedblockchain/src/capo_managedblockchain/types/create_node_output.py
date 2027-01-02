"""Generated from Smithy shape ``com.amazonaws.managedblockchain#CreateNodeOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.resource_id_string


class CreateNodeOutput(TypedDict, closed=True):
    node_id: NotRequired[
        "capo_managedblockchain.types.resource_id_string.ResourceIdString"
    ]
    """<p>The unique identifier of the node.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateNodeOutput:
    out: CreateNodeOutput = {}  # type: ignore[typeddict-item]
    if data.get("NodeId") is not None:
        out["node_id"] = data["NodeId"]
    return out
