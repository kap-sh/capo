"""Generated from Smithy shape ``com.amazonaws.omics#FileInformation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.read_set_s3_access


class FileInformation(TypedDict, closed=True):
    total_parts: NotRequired["int"]
    """<p>The file's total parts.</p>"""
    part_size: NotRequired["int"]
    """<p>The file's part size.</p>"""
    content_length: NotRequired["int"]
    """<p>The file's content length.</p>"""
    s3_access: NotRequired["capo_omics.types.read_set_s3_access.ReadSetS3Access"]
    """<p>The S3 URI metadata of a sequence store.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FileInformation:
    out: FileInformation = {}  # type: ignore[typeddict-item]
    if data.get("totalParts") is not None:
        out["total_parts"] = data["totalParts"]
    if data.get("partSize") is not None:
        out["part_size"] = data["partSize"]
    if data.get("contentLength") is not None:
        out["content_length"] = data["contentLength"]
    if data.get("s3Access") is not None:
        import capo_omics.types.read_set_s3_access

        out["s3_access"] = capo_omics.types.read_set_s3_access._deserialize_json(
            data["s3Access"]
        )
    return out
