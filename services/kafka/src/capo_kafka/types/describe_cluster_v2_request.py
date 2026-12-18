"""Generated from Smithy shape ``com.amazonaws.kafka#DescribeClusterV2Request``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string


class DescribeClusterV2Request(TypedDict, closed=True):
    cluster_arn: "capo_kafka.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) that uniquely identifies the cluster.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeClusterV2Request) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeClusterV2Request:
    out: DescribeClusterV2Request = {}  # type: ignore[typeddict-item]
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    else:
        out["cluster_arn"] = ""
    return out
