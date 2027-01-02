"""Generated from Smithy shape ``com.amazonaws.macie2#ResourcesAffected``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.s3_bucket
    import capo_macie2.types.s3_object


class ResourcesAffected(TypedDict, closed=True):
    s3_bucket: NotRequired["capo_macie2.types.s3_bucket.S3Bucket"]
    """<p>The details of the S3 bucket that the finding applies to.</p>"""
    s3_object: NotRequired["capo_macie2.types.s3_object.S3Object"]
    """<p>The details of the S3 object that the finding applies to.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourcesAffected:
    out: ResourcesAffected = {}  # type: ignore[typeddict-item]
    if data.get("s3Bucket") is not None:
        import capo_macie2.types.s3_bucket

        out["s3_bucket"] = capo_macie2.types.s3_bucket._deserialize_json(
            data["s3Bucket"]
        )
    if data.get("s3Object") is not None:
        import capo_macie2.types.s3_object

        out["s3_object"] = capo_macie2.types.s3_object._deserialize_json(
            data["s3Object"]
        )
    return out
