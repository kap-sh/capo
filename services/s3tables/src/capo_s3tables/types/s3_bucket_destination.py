"""Generated from Smithy shape ``com.amazonaws.s3tables#S3BucketDestination``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.account_id
    import capo_s3tables.types.encryption_configuration
    import capo_s3tables.types.s3_bucket_arn
    import capo_s3tables.types.storage_lens_output_format
    import capo_s3tables.types.storage_lens_output_schema_version


class S3BucketDestination(TypedDict, closed=True):
    format: "capo_s3tables.types.storage_lens_output_format.StorageLensOutputFormat"
    """<p>The format of the export files.</p>"""
    output_schema_version: "capo_s3tables.types.storage_lens_output_schema_version.StorageLensOutputSchemaVersion"
    """<p>The schema version of the export files.</p>"""
    account_id: "capo_s3tables.types.account_id.AccountId"
    """<p>The ID of the account that owns the bucket.</p>"""
    arn: "capo_s3tables.types.s3_bucket_arn.S3BucketARN"
    """<p>The Amazon Resource Name (ARN) of the bucket, such as <code>arn:aws:s3:::amzn-s3-demo-bucket</code>.</p>"""
    prefix: NotRequired["str"]
    """<p>The prefix in the bucket where S3 Storage Lens delivers the export files.</p>"""
    encryption: NotRequired[
        "capo_s3tables.types.encryption_configuration.EncryptionConfiguration"
    ]
    """<p>The server-side encryption for the export files. To use SSE-KMS, set <code>sseAlgorithm</code> to <code>aws:kms</code> and specify <code>kmsKeyArn</code>. The KMS key must be in the same Region as the configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: S3BucketDestination) -> dict:
    out: dict = {}
    import capo_s3tables.types.storage_lens_output_format

    out["format"] = capo_s3tables.types.storage_lens_output_format._serialize_json(
        value["format"]
    )
    import capo_s3tables.types.storage_lens_output_schema_version

    out["outputSchemaVersion"] = (
        capo_s3tables.types.storage_lens_output_schema_version._serialize_json(
            value["output_schema_version"]
        )
    )
    out["accountId"] = value["account_id"]
    out["arn"] = value["arn"]
    if "prefix" in value:
        out["prefix"] = value["prefix"]
    if "encryption" in value:
        import capo_s3tables.types.encryption_configuration

        out["encryption"] = (
            capo_s3tables.types.encryption_configuration._serialize_json(
                value["encryption"]
            )
        )
    return out


def _deserialize_json(data: dict) -> S3BucketDestination:
    out: S3BucketDestination = {}  # type: ignore[typeddict-item]
    if data.get("format") is not None:
        import capo_s3tables.types.storage_lens_output_format

        out["format"] = (
            capo_s3tables.types.storage_lens_output_format._deserialize_json(
                data["format"]
            )
        )
    else:
        import typing

        out["format"] = typing.cast(
            "capo_s3tables.types.storage_lens_output_format.StorageLensOutputFormat", ""
        )
    if data.get("outputSchemaVersion") is not None:
        import capo_s3tables.types.storage_lens_output_schema_version

        out["output_schema_version"] = (
            capo_s3tables.types.storage_lens_output_schema_version._deserialize_json(
                data["outputSchemaVersion"]
            )
        )
    else:
        import typing

        out["output_schema_version"] = typing.cast(
            "capo_s3tables.types.storage_lens_output_schema_version.StorageLensOutputSchemaVersion",
            "",
        )
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    else:
        out["account_id"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("prefix") is not None:
        out["prefix"] = data["prefix"]
    if data.get("encryption") is not None:
        import capo_s3tables.types.encryption_configuration

        out["encryption"] = (
            capo_s3tables.types.encryption_configuration._deserialize_json(
                data["encryption"]
            )
        )
    return out
