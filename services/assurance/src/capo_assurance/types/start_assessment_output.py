"""Generated from Smithy shape ``com.amazonaws.assurance#StartAssessmentOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.assessment_id


class StartAssessmentOutput(TypedDict, closed=True):
    assessment_id: NotRequired["capo_assurance.types.assessment_id.AssessmentId"]
    """<p>The identifier of the newly started assessment.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: StartAssessmentOutput) -> dict:
    out: dict = {}
    if "assessment_id" in value:
        out["assessmentId"] = value["assessment_id"]
    return out


def deserialize_cbor(data: dict) -> StartAssessmentOutput:
    out: StartAssessmentOutput = {}  # type: ignore[typeddict-item]
    if data.get("assessmentId") is not None:
        out["assessment_id"] = data["assessmentId"]
    return out
