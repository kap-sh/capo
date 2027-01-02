"""Generated from Smithy shape ``com.amazonaws.guardduty#S3Object``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string


class S3Object(TypedDict, closed=True):
    e_tag: NotRequired["capo_guardduty.types.string.String"]
    """<p>The entity tag is a hash of the Amazon S3 object. The ETag reflects changes only to the contents of an object, and not its metadata.</p>"""
    key: NotRequired["capo_guardduty.types.string.String"]
    """<p>The key of the Amazon S3 object.</p>"""
    version_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The version Id of the Amazon S3 object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> S3Object:
    out: S3Object = {}  # type: ignore[typeddict-item]
    if data.get("eTag") is not None:
        out["e_tag"] = data["eTag"]
    if data.get("key") is not None:
        out["key"] = data["key"]
    if data.get("versionId") is not None:
        out["version_id"] = data["versionId"]
    return out
