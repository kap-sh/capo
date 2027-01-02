"""Generated from Smithy shape ``com.amazonaws.assurance#S3ConnectionConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.expected_bucket_owner
    import capo_assurance.types.source_uri


class S3ConnectionConfig(TypedDict, closed=True):
    source_uri: "capo_assurance.types.source_uri.SourceUri"
    """<p>The S3 URI of the bucket or prefix, for example <code>s3://amzn-s3-demo-bucket/compliance/</code>. The bucket must be in the same AWS Region as the governance environment.</p>"""
    expected_bucket_owner: NotRequired[
        "capo_assurance.types.expected_bucket_owner.ExpectedBucketOwner"
    ]
    """<p>The ID of the AWS account that must own the bucket. Required for a bucket in another account. AWS Assurance sends this value with each request to the bucket, and the request fails if a different account owns the bucket.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: S3ConnectionConfig) -> dict:
    out: dict = {}
    out["sourceUri"] = value["source_uri"]
    if "expected_bucket_owner" in value:
        out["expectedBucketOwner"] = value["expected_bucket_owner"]
    return out
