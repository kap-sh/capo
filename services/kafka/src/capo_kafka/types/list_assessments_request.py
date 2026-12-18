"""Generated from Smithy shape ``com.amazonaws.kafka#ListAssessmentsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.max_results


class ListAssessmentsRequest(TypedDict, closed=True):
    assessment_type: NotRequired["capo_kafka.types.__string.__string"]
    """<p>Optional filter. The type of assessment to filter by.</p>"""
    cluster_arn: "capo_kafka.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the cluster to list assessments for.</p>"""
    max_results: NotRequired["capo_kafka.types.max_results.MaxResults"]
    """<p>Maximum number of assessments to return. Default 25, maximum 100.</p>"""
    next_token: NotRequired["capo_kafka.types.__string.__string"]
    """<p>If the response is truncated, it returns a nextToken. Send this in the subsequent request to get the remaining results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListAssessmentsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListAssessmentsRequest:
    out: ListAssessmentsRequest = {}  # type: ignore[typeddict-item]
    if data.get("AssessmentType") is not None:
        out["assessment_type"] = data["AssessmentType"]
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    else:
        out["cluster_arn"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
