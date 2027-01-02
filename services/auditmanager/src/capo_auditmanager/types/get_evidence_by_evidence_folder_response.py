"""Generated from Smithy shape ``com.amazonaws.auditmanager#GetEvidenceByEvidenceFolderResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.evidence_list
    import capo_auditmanager.types.token


class GetEvidenceByEvidenceFolderResponse(TypedDict, closed=True):
    evidence: NotRequired["capo_auditmanager.types.evidence_list.EvidenceList"]
    """<p> The list of evidence that the <code>GetEvidenceByEvidenceFolder</code> API returned. </p>"""
    next_token: NotRequired["capo_auditmanager.types.token.Token"]
    """<p> The pagination token that's used to fetch the next set of results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetEvidenceByEvidenceFolderResponse:
    out: GetEvidenceByEvidenceFolderResponse = {}  # type: ignore[typeddict-item]
    if data.get("evidence") is not None:
        import capo_auditmanager.types.evidence_list

        out["evidence"] = capo_auditmanager.types.evidence_list._deserialize_json(
            data["evidence"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
