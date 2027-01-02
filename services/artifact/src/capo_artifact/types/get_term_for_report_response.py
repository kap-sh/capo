"""Generated from Smithy shape ``com.amazonaws.artifact#GetTermForReportResponse``."""

from typing_extensions import NotRequired, TypedDict


class GetTermForReportResponse(TypedDict, closed=True):
    document_presigned_url: NotRequired["str"]
    """<p>Presigned S3 url to access the term content.</p>"""
    term_token: NotRequired["str"]
    """<p>Unique token representing this request event.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTermForReportResponse:
    out: GetTermForReportResponse = {}  # type: ignore[typeddict-item]
    if data.get("documentPresignedUrl") is not None:
        out["document_presigned_url"] = data["documentPresignedUrl"]
    if data.get("termToken") is not None:
        out["term_token"] = data["termToken"]
    return out
