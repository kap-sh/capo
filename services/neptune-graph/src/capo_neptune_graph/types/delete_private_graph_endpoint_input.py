"""Generated from Smithy shape ``com.amazonaws.neptunegraph#DeletePrivateGraphEndpointInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_neptune_graph.types.graph_identifier
    import capo_neptune_graph.types.vpc_id


class DeletePrivateGraphEndpointInput(TypedDict, closed=True):
    graph_identifier: "capo_neptune_graph.types.graph_identifier.GraphIdentifier"
    """<p>The unique identifier of the Neptune Analytics graph.</p>"""
    vpc_id: "capo_neptune_graph.types.vpc_id.VpcId"
    """<p>The ID of the VPC where the private endpoint is located.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeletePrivateGraphEndpointInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeletePrivateGraphEndpointInput:
    out: DeletePrivateGraphEndpointInput = {}  # type: ignore[typeddict-item]
    if data.get("graphIdentifier") is not None:
        out["graph_identifier"] = data["graphIdentifier"]
    else:
        out["graph_identifier"] = ""
    if data.get("vpcId") is not None:
        out["vpc_id"] = data["vpcId"]
    else:
        out["vpc_id"] = ""
    return out
