"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#NodeCounts``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.number


class NodeCounts(TypedDict, closed=True):
    total_nodes: "capo_iotfleetwise.types.number.number"
    """<p>The total number of nodes in a vehicle network.</p>"""
    total_branches: "capo_iotfleetwise.types.number.number"
    """<p>The total number of nodes in a vehicle network that represent branches.</p>"""
    total_sensors: "capo_iotfleetwise.types.number.number"
    """<p>The total number of nodes in a vehicle network that represent sensors.</p>"""
    total_attributes: "capo_iotfleetwise.types.number.number"
    """<p>The total number of nodes in a vehicle network that represent attributes.</p>"""
    total_actuators: "capo_iotfleetwise.types.number.number"
    """<p>The total number of nodes in a vehicle network that represent actuators.</p>"""
    total_structs: "capo_iotfleetwise.types.number.number"
    """<p>The total structure for the node.</p>"""
    total_properties: "capo_iotfleetwise.types.number.number"
    """<p>The total properties for the node.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> NodeCounts:
    out: NodeCounts = {}  # type: ignore[typeddict-item]
    if data.get("totalNodes") is not None:
        out["total_nodes"] = data["totalNodes"]
    else:
        out["total_nodes"] = 0
    if data.get("totalBranches") is not None:
        out["total_branches"] = data["totalBranches"]
    else:
        out["total_branches"] = 0
    if data.get("totalSensors") is not None:
        out["total_sensors"] = data["totalSensors"]
    else:
        out["total_sensors"] = 0
    if data.get("totalAttributes") is not None:
        out["total_attributes"] = data["totalAttributes"]
    else:
        out["total_attributes"] = 0
    if data.get("totalActuators") is not None:
        out["total_actuators"] = data["totalActuators"]
    else:
        out["total_actuators"] = 0
    if data.get("totalStructs") is not None:
        out["total_structs"] = data["totalStructs"]
    else:
        out["total_structs"] = 0
    if data.get("totalProperties") is not None:
        out["total_properties"] = data["totalProperties"]
    else:
        out["total_properties"] = 0
    return out
