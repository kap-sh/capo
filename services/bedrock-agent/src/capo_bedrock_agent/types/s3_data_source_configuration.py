"""Generated from Smithy shape ``com.amazonaws.bedrockagent#S3DataSourceConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent.types.bucket_owner_account_id
    import capo_bedrock_agent.types.s3_bucket_arn
    import capo_bedrock_agent.types.s3_prefixes


class S3DataSourceConfiguration(TypedDict, closed=True):
    bucket_arn: "capo_bedrock_agent.types.s3_bucket_arn.S3BucketArn"
    """<p>The Amazon Resource Name (ARN) of the S3 bucket that contains your data.</p>"""
    inclusion_prefixes: NotRequired["capo_bedrock_agent.types.s3_prefixes.S3Prefixes"]
    """<p>A list of S3 prefixes to include certain files or content. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-prefixes.html">Organizing objects using prefixes</a>.</p>"""
    bucket_owner_account_id: NotRequired[
        "capo_bedrock_agent.types.bucket_owner_account_id.BucketOwnerAccountId"
    ]
    """<p>The account ID for the owner of the S3 bucket.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: S3DataSourceConfiguration) -> dict:
    out: dict = {}
    out["bucketArn"] = value["bucket_arn"]
    if "inclusion_prefixes" in value:
        import capo_bedrock_agent.types.s3_prefixes

        out["inclusionPrefixes"] = capo_bedrock_agent.types.s3_prefixes._serialize_json(
            value["inclusion_prefixes"]
        )
    if "bucket_owner_account_id" in value:
        out["bucketOwnerAccountId"] = value["bucket_owner_account_id"]
    return out


def _deserialize_json(data: dict) -> S3DataSourceConfiguration:
    out: S3DataSourceConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("bucketArn") is not None:
        out["bucket_arn"] = data["bucketArn"]
    else:
        out["bucket_arn"] = ""
    if data.get("inclusionPrefixes") is not None:
        import capo_bedrock_agent.types.s3_prefixes

        out["inclusion_prefixes"] = (
            capo_bedrock_agent.types.s3_prefixes._deserialize_json(
                data["inclusionPrefixes"]
            )
        )
    if data.get("bucketOwnerAccountId") is not None:
        out["bucket_owner_account_id"] = data["bucketOwnerAccountId"]
    return out


def _redact_sensitive(value: S3DataSourceConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "inclusion_prefixes" in value:
        import capo_bedrock_agent.types.s3_prefixes

        out["inclusion_prefixes"] = (
            capo_bedrock_agent.types.s3_prefixes._redact_sensitive(
                value["inclusion_prefixes"]
            )
        )
    return out
