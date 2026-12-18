"""Generated from Smithy shape ``com.amazonaws.kafka#ListTopicReassignmentsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.max_results


class ListTopicReassignmentsRequest(TypedDict, closed=True):
    cluster_arn: "capo_kafka.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the cluster.</p>"""
    max_results: NotRequired["capo_kafka.types.max_results.MaxResults"]
    """<p>Maximum number of reassignment operations to return. Default 50, maximum 100.</p>"""
    next_token: NotRequired["capo_kafka.types.__string.__string"]
    """<p>If the response is truncated, it returns a nextToken. Send this in the subsequent request to get the remaining results.</p>"""
    status_filter: NotRequired["capo_kafka.types.__string.__string"]
    """<p>Optional filter. Only return reassignments matching these statuses.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListTopicReassignmentsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListTopicReassignmentsRequest:
    out: ListTopicReassignmentsRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    else:
        out["cluster_arn"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("StatusFilter") is not None:
        out["status_filter"] = data["StatusFilter"]
    return out
