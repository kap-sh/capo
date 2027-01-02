"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#PackageSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.s3_bucket_name
    import capo_elasticsearch_service.types.s3_key


class PackageSource(TypedDict, closed=True):
    s3_bucket_name: NotRequired[
        "capo_elasticsearch_service.types.s3_bucket_name.S3BucketName"
    ]
    """<p>Name of the bucket containing the package.</p>"""
    s3_key: NotRequired["capo_elasticsearch_service.types.s3_key.S3Key"]
    """<p>Key (file name) of the package.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PackageSource) -> dict:
    out: dict = {}
    if "s3_bucket_name" in value:
        out["S3BucketName"] = value["s3_bucket_name"]
    if "s3_key" in value:
        out["S3Key"] = value["s3_key"]
    return out
