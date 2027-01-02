"""Generated from Smithy shape ``com.amazonaws.panorama#NodeInputPort``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.description
    import capo_panorama.types.max_connections
    import capo_panorama.types.port_default_value
    import capo_panorama.types.port_name
    import capo_panorama.types.port_type


class NodeInputPort(TypedDict, closed=True):
    name: NotRequired["capo_panorama.types.port_name.PortName"]
    """<p>The input port's name.</p>"""
    description: NotRequired["capo_panorama.types.description.Description"]
    """<p>The input port's description.</p>"""
    type: NotRequired["capo_panorama.types.port_type.PortType"]
    """<p>The input port's type.</p>"""
    default_value: NotRequired[
        "capo_panorama.types.port_default_value.PortDefaultValue"
    ]
    """<p>The input port's default value.</p>"""
    max_connections: "capo_panorama.types.max_connections.MaxConnections"
    """<p>The input port's max connections.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NodeInputPort:
    out: NodeInputPort = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("DefaultValue") is not None:
        out["default_value"] = data["DefaultValue"]
    if data.get("MaxConnections") is not None:
        out["max_connections"] = data["MaxConnections"]
    else:
        out["max_connections"] = 0
    return out
