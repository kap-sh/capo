"""Generated from Smithy shape ``com.amazonaws.kafka#DeleteAssessmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string


class DeleteAssessmentRequest(TypedDict, closed=True):
    assessment_arn: "capo_kafka.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the assessment to delete.</p>"""
    cluster_arn: "capo_kafka.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the cluster.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteAssessmentRequest) -> dict:
    out: dict = {}
    return out
