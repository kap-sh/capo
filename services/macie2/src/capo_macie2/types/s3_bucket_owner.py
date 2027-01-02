"""Generated from Smithy shape ``com.amazonaws.macie2#S3BucketOwner``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string


class S3BucketOwner(TypedDict, closed=True):
    display_name: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The display name of the account that owns the bucket.</p>"""
    id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The canonical user ID for the account that owns the bucket.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> S3BucketOwner:
    out: S3BucketOwner = {}  # type: ignore[typeddict-item]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    return out
