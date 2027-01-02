"""Generated from Smithy shape ``com.amazonaws.finspace#CodeConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.s3_bucket
    import capo_finspace.types.s3_key
    import capo_finspace.types.s3_object_version


class CodeConfiguration(TypedDict, closed=True):
    s3_bucket: NotRequired["capo_finspace.types.s3_bucket.S3Bucket"]
    """<p>A unique name for the S3 bucket.</p>"""
    s3_key: NotRequired["capo_finspace.types.s3_key.S3Key"]
    """<p>The full S3 path (excluding bucket) to the .zip file. This file contains the code that is loaded onto the cluster when it's started.</p>"""
    s3_object_version: NotRequired[
        "capo_finspace.types.s3_object_version.S3ObjectVersion"
    ]
    """<p>The version of an S3 object.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CodeConfiguration) -> dict:
    out: dict = {}
    if "s3_bucket" in value:
        out["s3Bucket"] = value["s3_bucket"]
    if "s3_key" in value:
        out["s3Key"] = value["s3_key"]
    if "s3_object_version" in value:
        out["s3ObjectVersion"] = value["s3_object_version"]
    return out


def _deserialize_json(data: dict) -> CodeConfiguration:
    out: CodeConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("s3Bucket") is not None:
        out["s3_bucket"] = data["s3Bucket"]
    if data.get("s3Key") is not None:
        out["s3_key"] = data["s3Key"]
    if data.get("s3ObjectVersion") is not None:
        out["s3_object_version"] = data["s3ObjectVersion"]
    return out
