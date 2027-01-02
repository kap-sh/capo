"""Generated from Smithy shape ``com.amazonaws.pcs#GetQueueRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pcs.types.cluster_identifier
    import capo_pcs.types.queue_identifier


class GetQueueRequest(TypedDict, closed=True):
    cluster_identifier: "capo_pcs.types.cluster_identifier.ClusterIdentifier"
    """<p>The name or ID of the cluster of the queue.</p>"""
    queue_identifier: "capo_pcs.types.queue_identifier.QueueIdentifier"
    """<p>The name or ID of the queue.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetQueueRequest) -> dict:
    out: dict = {}
    out["clusterIdentifier"] = value["cluster_identifier"]
    out["queueIdentifier"] = value["queue_identifier"]
    return out
