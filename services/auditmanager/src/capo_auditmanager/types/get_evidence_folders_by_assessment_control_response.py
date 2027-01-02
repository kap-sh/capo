"""Generated from Smithy shape ``com.amazonaws.auditmanager#GetEvidenceFoldersByAssessmentControlResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.assessment_evidence_folders
    import capo_auditmanager.types.token


class GetEvidenceFoldersByAssessmentControlResponse(TypedDict, closed=True):
    evidence_folders: NotRequired[
        "capo_auditmanager.types.assessment_evidence_folders.AssessmentEvidenceFolders"
    ]
    """<p> The list of evidence folders that the <code>GetEvidenceFoldersByAssessmentControl</code> API returned. </p>"""
    next_token: NotRequired["capo_auditmanager.types.token.Token"]
    """<p> The pagination token that's used to fetch the next set of results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetEvidenceFoldersByAssessmentControlResponse:
    out: GetEvidenceFoldersByAssessmentControlResponse = {}  # type: ignore[typeddict-item]
    if data.get("evidenceFolders") is not None:
        import capo_auditmanager.types.assessment_evidence_folders

        out["evidence_folders"] = (
            capo_auditmanager.types.assessment_evidence_folders._deserialize_json(
                data["evidenceFolders"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
