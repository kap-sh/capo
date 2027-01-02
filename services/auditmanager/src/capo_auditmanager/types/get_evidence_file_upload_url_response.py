"""Generated from Smithy shape ``com.amazonaws.auditmanager#GetEvidenceFileUploadUrlResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.non_empty_string


class GetEvidenceFileUploadUrlResponse(TypedDict, closed=True):
    evidence_file_name: NotRequired[
        "capo_auditmanager.types.non_empty_string.NonEmptyString"
    ]
    """<p>The name of the uploaded manual evidence file that the presigned URL was generated for.</p>"""
    upload_url: NotRequired["capo_auditmanager.types.non_empty_string.NonEmptyString"]
    """<p>The presigned URL that was generated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetEvidenceFileUploadUrlResponse:
    out: GetEvidenceFileUploadUrlResponse = {}  # type: ignore[typeddict-item]
    if data.get("evidenceFileName") is not None:
        out["evidence_file_name"] = data["evidenceFileName"]
    if data.get("uploadUrl") is not None:
        out["upload_url"] = data["uploadUrl"]
    return out
