"""Generated from Smithy shape ``com.amazonaws.opensearch#IngestionStreamBucketConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.ingestion_bucket_owner_account_id
    import capo_opensearch.types.ingestion_initial_scan
    import capo_opensearch.types.ingestion_s3_bucket_name_or_arn


class IngestionStreamBucketConfig(TypedDict, closed=True):
    bucket: "capo_opensearch.types.ingestion_s3_bucket_name_or_arn.IngestionS3BucketNameOrArn"
    """<p>The name or Amazon Resource Name (ARN) of the Amazon S3 bucket to ingest data from.</p>"""
    bucket_owner_account_id: NotRequired[
        "capo_opensearch.types.ingestion_bucket_owner_account_id.IngestionBucketOwnerAccountId"
    ]
    """<p>The Amazon Web Services account ID that owns the Amazon S3 bucket. If omitted, the bucket is assumed to be owned by the same account as the one in <code>SqsArn</code>. For cross-account buckets, you must set this value to the account ID of the bucket owner.</p>"""
    initial_scan: NotRequired[
        "capo_opensearch.types.ingestion_initial_scan.IngestionInitialScan"
    ]
    """<p>Specifies whether to perform a one-time scan of the objects that already exist in the bucket before the stream begins processing Amazon S3 event notifications. If <code>DISABLED</code>, only new objects are ingested.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IngestionStreamBucketConfig) -> dict:
    out: dict = {}
    out["Bucket"] = value["bucket"]
    if "bucket_owner_account_id" in value:
        out["BucketOwnerAccountId"] = value["bucket_owner_account_id"]
    if "initial_scan" in value:
        import capo_opensearch.types.ingestion_initial_scan

        out["InitialScan"] = (
            capo_opensearch.types.ingestion_initial_scan._serialize_json(
                value["initial_scan"]
            )
        )
    return out


def _deserialize_json(data: dict) -> IngestionStreamBucketConfig:
    out: IngestionStreamBucketConfig = {}  # type: ignore[typeddict-item]
    if data.get("Bucket") is not None:
        out["bucket"] = data["Bucket"]
    else:
        out["bucket"] = ""
    if data.get("BucketOwnerAccountId") is not None:
        out["bucket_owner_account_id"] = data["BucketOwnerAccountId"]
    if data.get("InitialScan") is not None:
        import capo_opensearch.types.ingestion_initial_scan

        out["initial_scan"] = (
            capo_opensearch.types.ingestion_initial_scan._deserialize_json(
                data["InitialScan"]
            )
        )
    return out
