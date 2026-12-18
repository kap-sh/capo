"""Generated from Smithy shape ``com.amazonaws.kafka#GetBootstrapBrokersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string


class GetBootstrapBrokersRequest(TypedDict, closed=True):
    cluster_arn: "capo_kafka.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) that uniquely identifies the cluster.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetBootstrapBrokersRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetBootstrapBrokersRequest:
    out: GetBootstrapBrokersRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    else:
        out["cluster_arn"] = ""
    return out
