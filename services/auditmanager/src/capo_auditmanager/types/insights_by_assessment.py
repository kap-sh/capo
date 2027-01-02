"""Generated from Smithy shape ``com.amazonaws.auditmanager#InsightsByAssessment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.nullable_integer
    import capo_auditmanager.types.timestamp


class InsightsByAssessment(TypedDict, closed=True):
    noncompliant_evidence_count: NotRequired[
        "capo_auditmanager.types.nullable_integer.NullableInteger"
    ]
    """<p>The number of compliance check evidence that Audit Manager classified as non-compliant. This includes evidence that was collected from Security Hub CSPM with a <i>Fail</i> ruling, or collected from Config with a <i>Non-compliant</i> ruling. </p>"""
    compliant_evidence_count: NotRequired[
        "capo_auditmanager.types.nullable_integer.NullableInteger"
    ]
    """<p>The number of compliance check evidence that Audit Manager classified as compliant. This includes evidence that was collected from Security Hub CSPM with a <i>Pass</i> ruling, or collected from Config with a <i>Compliant</i> ruling. </p>"""
    inconclusive_evidence_count: NotRequired[
        "capo_auditmanager.types.nullable_integer.NullableInteger"
    ]
    """<p>The amount of evidence without a compliance check ruling. Evidence is inconclusive if the associated control uses Security Hub CSPM or Config as a data source and you didn't enable those services. This is also the case if a control uses a data source that doesn’t support compliance checks (for example, manual evidence, API calls, or CloudTrail). </p> <note> <p>If evidence has a compliance check status of <i>not applicable</i>, it's classified as <i>inconclusive</i> in <code>InsightsByAssessment</code> data.</p> </note>"""
    assessment_controls_count_by_noncompliant_evidence: NotRequired[
        "capo_auditmanager.types.nullable_integer.NullableInteger"
    ]
    """<p>The number of assessment controls that collected non-compliant evidence on the <code>lastUpdated</code> date. </p>"""
    total_assessment_controls_count: NotRequired[
        "capo_auditmanager.types.nullable_integer.NullableInteger"
    ]
    """<p>The total number of controls in the assessment. </p>"""
    last_updated: NotRequired["capo_auditmanager.types.timestamp.Timestamp"]
    """<p>The time when the assessment insights were last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InsightsByAssessment:
    out: InsightsByAssessment = {}  # type: ignore[typeddict-item]
    if data.get("noncompliantEvidenceCount") is not None:
        out["noncompliant_evidence_count"] = data["noncompliantEvidenceCount"]
    if data.get("compliantEvidenceCount") is not None:
        out["compliant_evidence_count"] = data["compliantEvidenceCount"]
    if data.get("inconclusiveEvidenceCount") is not None:
        out["inconclusive_evidence_count"] = data["inconclusiveEvidenceCount"]
    if data.get("assessmentControlsCountByNoncompliantEvidence") is not None:
        out["assessment_controls_count_by_noncompliant_evidence"] = data[
            "assessmentControlsCountByNoncompliantEvidence"
        ]
    if data.get("totalAssessmentControlsCount") is not None:
        out["total_assessment_controls_count"] = data["totalAssessmentControlsCount"]
    if data.get("lastUpdated") is not None:
        import capo_auditmanager.types.timestamp

        out["last_updated"] = capo_auditmanager.types.timestamp._deserialize_json(
            data["lastUpdated"]
        )
    return out
