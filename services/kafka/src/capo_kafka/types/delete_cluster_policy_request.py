"""Generated from Smithy shape ``com.amazonaws.kafka#DeleteClusterPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string


class DeleteClusterPolicyRequest(TypedDict, closed=True):
    cluster_arn: "capo_kafka.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the cluster.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteClusterPolicyRequest) -> dict:
    out: dict = {}
    return out
