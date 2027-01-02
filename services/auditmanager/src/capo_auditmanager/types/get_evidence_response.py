"""Generated from Smithy shape ``com.amazonaws.auditmanager#GetEvidenceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.evidence


class GetEvidenceResponse(TypedDict, closed=True):
    evidence: NotRequired["capo_auditmanager.types.evidence.Evidence"]
    """<p> The evidence that the <code>GetEvidence</code> API returned. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetEvidenceResponse:
    out: GetEvidenceResponse = {}  # type: ignore[typeddict-item]
    if data.get("evidence") is not None:
        import capo_auditmanager.types.evidence

        out["evidence"] = capo_auditmanager.types.evidence._deserialize_json(
            data["evidence"]
        )
    return out
