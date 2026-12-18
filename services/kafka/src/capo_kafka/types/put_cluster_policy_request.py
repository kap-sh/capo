"""Generated from Smithy shape ``com.amazonaws.kafka#PutClusterPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string


class PutClusterPolicyRequest(TypedDict, closed=True):
    cluster_arn: "capo_kafka.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the cluster.</p>"""
    current_version: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The policy version.</p>"""
    policy: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The policy.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutClusterPolicyRequest) -> dict:
    out: dict = {}
    if "current_version" in value:
        out["currentVersion"] = value["current_version"]
    if "policy" in value:
        out["policy"] = value["policy"]
    return out


def deserialize_json(data: dict) -> PutClusterPolicyRequest:
    out: PutClusterPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    else:
        out["cluster_arn"] = ""
    if data.get("currentVersion") is not None:
        out["current_version"] = data["currentVersion"]
    if data.get("policy") is not None:
        out["policy"] = data["policy"]
    return out
