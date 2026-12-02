"""Generated from Smithy shape ``com.amazonaws.glue#S3TablesConfigurationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.export_encryption_configuration
    import capo_glue.types.s3_table_bucket_arn


class S3TablesConfigurationResult(TypedDict, closed=True):
    table_bucket_arn: NotRequired[
        "capo_glue.types.s3_table_bucket_arn.S3TableBucketArn"
    ]
    """<p>The ARN of the S3 table bucket that holds the exported catalog metadata.</p>"""
    encryption_configuration: NotRequired[
        "capo_glue.types.export_encryption_configuration.ExportEncryptionConfiguration"
    ]
    """<p>The encryption configuration for the table bucket that holds the exported catalog metadata.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: S3TablesConfigurationResult) -> dict:
    out: dict = {}
    if "table_bucket_arn" in value:
        out["TableBucketArn"] = value["table_bucket_arn"]
    if "encryption_configuration" in value:
        import capo_glue.types.export_encryption_configuration

        out["EncryptionConfiguration"] = (
            capo_glue.types.export_encryption_configuration.serialize_aws_json_1_1(
                value["encryption_configuration"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> S3TablesConfigurationResult:
    out: S3TablesConfigurationResult = {}  # type: ignore[typeddict-item]
    if data.get("TableBucketArn") is not None:
        out["table_bucket_arn"] = data["TableBucketArn"]
    if data.get("EncryptionConfiguration") is not None:
        import capo_glue.types.export_encryption_configuration

        out["encryption_configuration"] = (
            capo_glue.types.export_encryption_configuration.deserialize_aws_json_1_1(
                data["EncryptionConfiguration"]
            )
        )
    return out
