"""Generated from Smithy shape ``com.amazonaws.auditmanager#CreateAssessmentReportResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.assessment_report


class CreateAssessmentReportResponse(TypedDict, closed=True):
    assessment_report: NotRequired[
        "capo_auditmanager.types.assessment_report.AssessmentReport"
    ]
    """<p> The new assessment report that the <code>CreateAssessmentReport</code> API returned. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateAssessmentReportResponse:
    out: CreateAssessmentReportResponse = {}  # type: ignore[typeddict-item]
    if data.get("assessmentReport") is not None:
        import capo_auditmanager.types.assessment_report

        out["assessment_report"] = (
            capo_auditmanager.types.assessment_report._deserialize_json(
                data["assessmentReport"]
            )
        )
    return out


def _redact_sensitive(value: CreateAssessmentReportResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "assessment_report" in value:
        import capo_auditmanager.types.assessment_report

        out["assessment_report"] = (
            capo_auditmanager.types.assessment_report._redact_sensitive(
                value["assessment_report"]
            )
        )
    return out
