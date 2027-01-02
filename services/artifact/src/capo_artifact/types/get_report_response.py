"""Generated from Smithy shape ``com.amazonaws.artifact#GetReportResponse``."""

from typing_extensions import NotRequired, TypedDict


class GetReportResponse(TypedDict, closed=True):
    document_presigned_url: NotRequired["str"]
    """<p>Presigned S3 url to access the report content.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetReportResponse:
    out: GetReportResponse = {}  # type: ignore[typeddict-item]
    if data.get("documentPresignedUrl") is not None:
        out["document_presigned_url"] = data["documentPresignedUrl"]
    return out
