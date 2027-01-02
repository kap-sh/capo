"""Generated from Smithy shape ``com.amazonaws.managedblockchain#GetNodeOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.node


class GetNodeOutput(TypedDict, closed=True):
    node: NotRequired["capo_managedblockchain.types.node.Node"]
    """<p>Properties of the node configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetNodeOutput:
    out: GetNodeOutput = {}  # type: ignore[typeddict-item]
    if data.get("Node") is not None:
        import capo_managedblockchain.types.node

        out["node"] = capo_managedblockchain.types.node._deserialize_json(data["Node"])
    return out
