"""Generated from Smithy shape ``com.amazonaws.kafka#ListClusterOperationsV2Request``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.max_results


class ListClusterOperationsV2Request(TypedDict, closed=True):
    cluster_arn: "capo_kafka.types.__string.__string"
    """The arn of the cluster whose operations are being requested."""
    max_results: NotRequired["capo_kafka.types.max_results.MaxResults"]
    """The maxResults of the query."""
    next_token: NotRequired["capo_kafka.types.__string.__string"]
    """The nextToken of the query."""


# --- restJson1 ser/de ---
def serialize_json(value: ListClusterOperationsV2Request) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListClusterOperationsV2Request:
    out: ListClusterOperationsV2Request = {}  # type: ignore[typeddict-item]
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    else:
        out["cluster_arn"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
