"""Generated from Smithy shape ``com.amazonaws.emr#RemoveAutoTerminationPolicyInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.cluster_id


class RemoveAutoTerminationPolicyInput(TypedDict, closed=True):
    cluster_id: NotRequired["capo_emr.types.cluster_id.ClusterId"]
    """<p>Specifies the ID of the Amazon EMR cluster from which the auto-termination policy will be removed.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RemoveAutoTerminationPolicyInput) -> dict:
    out: dict = {}
    if "cluster_id" in value:
        out["ClusterId"] = value["cluster_id"]
    return out
