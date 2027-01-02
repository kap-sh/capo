"""Generated from Smithy shape ``com.amazonaws.inspector2#Evidence``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.evidence_detail
    import capo_inspector2.types.evidence_rule
    import capo_inspector2.types.evidence_severity


class Evidence(TypedDict, closed=True):
    evidence_rule: NotRequired["capo_inspector2.types.evidence_rule.EvidenceRule"]
    """<p>The evidence rule.</p>"""
    evidence_detail: NotRequired["capo_inspector2.types.evidence_detail.EvidenceDetail"]
    """<p>The evidence details.</p>"""
    severity: NotRequired["capo_inspector2.types.evidence_severity.EvidenceSeverity"]
    """<p>The evidence severity.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Evidence:
    out: Evidence = {}  # type: ignore[typeddict-item]
    if data.get("evidenceRule") is not None:
        out["evidence_rule"] = data["evidenceRule"]
    if data.get("evidenceDetail") is not None:
        out["evidence_detail"] = data["evidenceDetail"]
    if data.get("severity") is not None:
        out["severity"] = data["severity"]
    return out
