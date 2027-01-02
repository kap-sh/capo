"""Generated from Smithy shape ``com.amazonaws.opensearch#IngestionStreamS3Source``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.ingestion_sqs_arn
    import capo_opensearch.types.ingestion_stream_bucket_configs


class IngestionStreamS3Source(TypedDict, closed=True):
    sqs_arn: "capo_opensearch.types.ingestion_sqs_arn.IngestionSqsArn"
    """<p>The Amazon Resource Name (ARN) of the Amazon SQS queue that receives Amazon S3 event notifications for the source buckets.</p>"""
    buckets: NotRequired[
        "capo_opensearch.types.ingestion_stream_bucket_configs.IngestionStreamBucketConfigs"
    ]
    """<p>The configuration for each Amazon S3 bucket that the ingestion stream ingests data from. You can specify up to 5 buckets.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IngestionStreamS3Source) -> dict:
    out: dict = {}
    out["SqsArn"] = value["sqs_arn"]
    if "buckets" in value:
        import capo_opensearch.types.ingestion_stream_bucket_configs

        out["Buckets"] = (
            capo_opensearch.types.ingestion_stream_bucket_configs._serialize_json(
                value["buckets"]
            )
        )
    return out


def _deserialize_json(data: dict) -> IngestionStreamS3Source:
    out: IngestionStreamS3Source = {}  # type: ignore[typeddict-item]
    if data.get("SqsArn") is not None:
        out["sqs_arn"] = data["SqsArn"]
    else:
        out["sqs_arn"] = ""
    if data.get("Buckets") is not None:
        import capo_opensearch.types.ingestion_stream_bucket_configs

        out["buckets"] = (
            capo_opensearch.types.ingestion_stream_bucket_configs._deserialize_json(
                data["Buckets"]
            )
        )
    return out
