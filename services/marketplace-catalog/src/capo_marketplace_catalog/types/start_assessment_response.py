"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#StartAssessmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.assessment_identifier


class StartAssessmentResponse(TypedDict, closed=True):
    assessment_id: NotRequired[
        "capo_marketplace_catalog.types.assessment_identifier.AssessmentIdentifier"
    ]
    """<p>The unique ID of the assessment that was started.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartAssessmentResponse:
    out: StartAssessmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("AssessmentId") is not None:
        out["assessment_id"] = data["AssessmentId"]
    return out
