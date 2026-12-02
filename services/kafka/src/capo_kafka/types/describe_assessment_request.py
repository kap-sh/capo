"""Generated from Smithy shape ``com.amazonaws.kafka#DescribeAssessmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string


class DescribeAssessmentRequest(TypedDict, closed=True):
    assessment_arn: "capo_kafka.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the assessment.</p>"""
    cluster_arn: "capo_kafka.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the cluster.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeAssessmentRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeAssessmentRequest:
    out: DescribeAssessmentRequest = {}  # type: ignore[typeddict-item]
    return out
