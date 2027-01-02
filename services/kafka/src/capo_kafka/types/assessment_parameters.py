"""Generated from Smithy shape ``com.amazonaws.kafka#AssessmentParameters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string_max256


class AssessmentParameters(TypedDict, closed=True):
    target_instance_type: NotRequired["capo_kafka.types.__string_max256.__stringMax256"]
    """<p>The target instance type to assess against (for example, express.m7g.large). Optional: when omitted, the assessment reports a recommended instance type as a CAPACITY finding. Supply it to assess readiness for a specific instance type.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AssessmentParameters) -> dict:
    out: dict = {}
    if "target_instance_type" in value:
        out["targetInstanceType"] = value["target_instance_type"]
    return out


def _deserialize_json(data: dict) -> AssessmentParameters:
    out: AssessmentParameters = {}  # type: ignore[typeddict-item]
    if data.get("targetInstanceType") is not None:
        out["target_instance_type"] = data["targetInstanceType"]
    return out
