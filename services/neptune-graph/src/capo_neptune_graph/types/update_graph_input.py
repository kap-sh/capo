"""Generated from Smithy shape ``com.amazonaws.neptunegraph#UpdateGraphInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptune_graph.types.compute_configuration
    import capo_neptune_graph.types.graph_identifier
    import capo_neptune_graph.types.provisioned_memory
    import capo_neptune_graph.types.replica_count


class UpdateGraphInput(TypedDict, closed=True):
    graph_identifier: "capo_neptune_graph.types.graph_identifier.GraphIdentifier"
    """<p>The unique identifier of the Neptune Analytics graph.</p>"""
    public_connectivity: NotRequired["bool"]
    """<p>Specifies whether or not the graph can be reachable over the internet. All access to graphs is IAM authenticated. (<code>true</code> to enable, or <code>false</code> to disable.</p>"""
    provisioned_memory: NotRequired[
        "capo_neptune_graph.types.provisioned_memory.ProvisionedMemory"
    ]
    """<p>The provisioned memory-optimized Neptune Capacity Units (m-NCUs) to use for the graph.</p> <p>Min = 16</p> <note> <p>This field is deprecated. We recommend using <code>computeConfiguration</code> instead.</p> </note>"""
    compute_configuration: NotRequired[
        "capo_neptune_graph.types.compute_configuration.ComputeConfiguration"
    ]
    """<p>The updated compute configuration for the graph. A graph session can be scaled up to a provisioned graph, and a provisioned graph can be scaled down to a graph session, as long as the data in the graph fits within the graph session.</p>"""
    deletion_protection: NotRequired["bool"]
    """<p>A value that indicates whether the graph has deletion protection enabled. The graph can't be deleted when deletion protection is enabled.</p>"""
    replica_count: NotRequired["capo_neptune_graph.types.replica_count.ReplicaCount"]
    """<p>The number of replicas to run for the graph in other Availability Zones. For example, set this to <code>2</code> to run two replicas alongside the primary.</p> <important> <p>Additional charges equivalent to the m-NCUs selected for the graph apply for each replica.</p> </important>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateGraphInput) -> dict:
    out: dict = {}
    if "public_connectivity" in value:
        out["publicConnectivity"] = value["public_connectivity"]
    if "provisioned_memory" in value:
        out["provisionedMemory"] = value["provisioned_memory"]
    if "compute_configuration" in value:
        import capo_neptune_graph.types.compute_configuration

        out["computeConfiguration"] = (
            capo_neptune_graph.types.compute_configuration._serialize_json(
                value["compute_configuration"]
            )
        )
    if "deletion_protection" in value:
        out["deletionProtection"] = value["deletion_protection"]
    if "replica_count" in value:
        out["replicaCount"] = value["replica_count"]
    return out
