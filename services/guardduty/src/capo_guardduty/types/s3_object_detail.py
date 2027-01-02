"""Generated from Smithy shape ``com.amazonaws.guardduty#S3ObjectDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string


class S3ObjectDetail(TypedDict, closed=True):
    object_arn: NotRequired["capo_guardduty.types.string.String"]
    """<p>Amazon Resource Name (ARN) of the S3 object.</p>"""
    key: NotRequired["capo_guardduty.types.string.String"]
    """<p>Key of the S3 object.</p>"""
    e_tag: NotRequired["capo_guardduty.types.string.String"]
    """<p>The entity tag is a hash of the S3 object. The ETag reflects changes only to the contents of an object, and not its metadata.</p>"""
    hash: NotRequired["capo_guardduty.types.string.String"]
    """<p>Hash of the threat detected in this finding.</p>"""
    version_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>Version ID of the object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> S3ObjectDetail:
    out: S3ObjectDetail = {}  # type: ignore[typeddict-item]
    if data.get("objectArn") is not None:
        out["object_arn"] = data["objectArn"]
    if data.get("key") is not None:
        out["key"] = data["key"]
    if data.get("eTag") is not None:
        out["e_tag"] = data["eTag"]
    if data.get("hash") is not None:
        out["hash"] = data["hash"]
    if data.get("versionId") is not None:
        out["version_id"] = data["versionId"]
    return out
