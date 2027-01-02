"""Generated from Smithy shape ``com.amazonaws.appmesh#DescribeVirtualNodeOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_app_mesh.errors import DeserializationError

if TYPE_CHECKING:
    import capo_app_mesh.types.virtual_node_data


class DescribeVirtualNodeOutput(TypedDict, closed=True):
    virtual_node: "capo_app_mesh.types.virtual_node_data.VirtualNodeData"
    """<p>The full description of your virtual node.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeVirtualNodeOutput:
    out: DescribeVirtualNodeOutput = {}  # type: ignore[typeddict-item]
    if data.get("virtualNode") is not None:
        import capo_app_mesh.types.virtual_node_data

        out["virtual_node"] = capo_app_mesh.types.virtual_node_data._deserialize_json(
            data["virtualNode"]
        )
    else:
        raise DeserializationError("DescribeVirtualNodeOutput.virtual_node required")
    return out
