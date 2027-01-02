"""Generated from Smithy shape ``com.amazonaws.macie2#BucketPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__boolean


class BucketPolicy(TypedDict, closed=True):
    allows_public_read_access: NotRequired["capo_macie2.types.__boolean.__boolean"]
    """<p>Specifies whether the bucket policy allows the general public to have read access to the bucket.</p>"""
    allows_public_write_access: NotRequired["capo_macie2.types.__boolean.__boolean"]
    """<p>Specifies whether the bucket policy allows the general public to have write access to the bucket.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BucketPolicy:
    out: BucketPolicy = {}  # type: ignore[typeddict-item]
    if data.get("allowsPublicReadAccess") is not None:
        out["allows_public_read_access"] = data["allowsPublicReadAccess"]
    if data.get("allowsPublicWriteAccess") is not None:
        out["allows_public_write_access"] = data["allowsPublicWriteAccess"]
    return out
