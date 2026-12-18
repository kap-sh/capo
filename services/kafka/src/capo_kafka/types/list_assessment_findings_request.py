"""Generated from Smithy shape ``com.amazonaws.kafka#ListAssessmentFindingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__integer_min1_max500
    import capo_kafka.types.__string


class ListAssessmentFindingsRequest(TypedDict, closed=True):
    assessment_arn: "capo_kafka.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the assessment.</p>"""
    category: NotRequired["capo_kafka.types.__string.__string"]
    """<p>Optional filter. Only return findings matching this category.</p>"""
    cluster_arn: "capo_kafka.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the cluster.</p>"""
    max_results: NotRequired[
        "capo_kafka.types.__integer_min1_max500.__integerMin1Max500"
    ]
    """<p>Maximum number of findings to return. Default 100, maximum 500.</p>"""
    next_token: NotRequired["capo_kafka.types.__string.__string"]
    """<p>If the response is truncated, it returns a nextToken. Send this in the subsequent request to get the remaining results.</p>"""
    severity: NotRequired["capo_kafka.types.__string.__string"]
    """<p>Optional filter. Only return findings matching this severity.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListAssessmentFindingsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListAssessmentFindingsRequest:
    out: ListAssessmentFindingsRequest = {}  # type: ignore[typeddict-item]
    if data.get("AssessmentArn") is not None:
        out["assessment_arn"] = data["AssessmentArn"]
    else:
        out["assessment_arn"] = ""
    if data.get("Category") is not None:
        out["category"] = data["Category"]
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    else:
        out["cluster_arn"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Severity") is not None:
        out["severity"] = data["Severity"]
    return out
