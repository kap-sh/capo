"""Generated from Smithy shape ``com.amazonaws.opensearch#IngestionJobS3Source``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.ingestion_bucket_owner_account_id
    import capo_opensearch.types.ingestion_s3_bucket_name_or_arn
    import capo_opensearch.types.ingestion_s3_key_prefix


class IngestionJobS3Source(TypedDict, closed=True):
    bucket: "capo_opensearch.types.ingestion_s3_bucket_name_or_arn.IngestionS3BucketNameOrArn"
    """<p>The name or Amazon Resource Name (ARN) of the Amazon S3 bucket to ingest data from.</p>"""
    bucket_owner_account_id: NotRequired[
        "capo_opensearch.types.ingestion_bucket_owner_account_id.IngestionBucketOwnerAccountId"
    ]
    """<p>The Amazon Web Services account ID that owns the Amazon S3 bucket.</p>"""
    key_prefix: NotRequired[
        "capo_opensearch.types.ingestion_s3_key_prefix.IngestionS3KeyPrefix"
    ]
    """<p>A key prefix that limits ingestion to objects in the Amazon S3 bucket whose keys begin with the prefix.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IngestionJobS3Source) -> dict:
    out: dict = {}
    out["Bucket"] = value["bucket"]
    if "bucket_owner_account_id" in value:
        out["BucketOwnerAccountId"] = value["bucket_owner_account_id"]
    if "key_prefix" in value:
        out["KeyPrefix"] = value["key_prefix"]
    return out


def _deserialize_json(data: dict) -> IngestionJobS3Source:
    out: IngestionJobS3Source = {}  # type: ignore[typeddict-item]
    if data.get("Bucket") is not None:
        out["bucket"] = data["Bucket"]
    else:
        out["bucket"] = ""
    if data.get("BucketOwnerAccountId") is not None:
        out["bucket_owner_account_id"] = data["BucketOwnerAccountId"]
    if data.get("KeyPrefix") is not None:
        out["key_prefix"] = data["KeyPrefix"]
    return out
