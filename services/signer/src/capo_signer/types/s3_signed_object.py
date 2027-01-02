"""Generated from Smithy shape ``com.amazonaws.signer#S3SignedObject``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_signer.types.bucket_name
    import capo_signer.types.key


class S3SignedObject(TypedDict, closed=True):
    bucket_name: NotRequired["capo_signer.types.bucket_name.BucketName"]
    """<p>Name of the S3 bucket.</p>"""
    key: NotRequired["capo_signer.types.key.Key"]
    """<p>Key name that uniquely identifies a signed code image in your bucket.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> S3SignedObject:
    out: S3SignedObject = {}  # type: ignore[typeddict-item]
    if data.get("bucketName") is not None:
        out["bucket_name"] = data["bucketName"]
    if data.get("key") is not None:
        out["key"] = data["key"]
    return out
