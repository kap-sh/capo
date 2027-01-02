"""Generated from Smithy shape ``com.amazonaws.assurance#AssessmentOutcomeEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.control_id


class AssessmentOutcomeEntry(TypedDict, closed=True):
    control_id: NotRequired["capo_assurance.types.control_id.ControlID"]
    """<p>The control this score is for. Absent at FRAMEWORK level, where the score spans the framework rather than any one control.</p>"""
    outcome_percentage: NotRequired["float"]
    """<p>The compliance score, from 0 to 100.</p>"""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AssessmentOutcomeEntry:
    out: AssessmentOutcomeEntry = {}  # type: ignore[typeddict-item]
    if data.get("controlId") is not None:
        out["control_id"] = data["controlId"]
    if data.get("outcomePercentage") is not None:
        out["outcome_percentage"] = float(data["outcomePercentage"])
    return out
