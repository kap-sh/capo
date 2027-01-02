"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#GetS3TableIntegrationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.encryption
    import capo_observabilityadmin.types.integration_status
    import capo_observabilityadmin.types.resource_arn


class GetS3TableIntegrationOutput(TypedDict, closed=True):
    arn: NotRequired["capo_observabilityadmin.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the S3 Table integration.</p>"""
    role_arn: NotRequired["capo_observabilityadmin.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the IAM role used by the S3 Table integration.</p>"""
    status: NotRequired[
        "capo_observabilityadmin.types.integration_status.IntegrationStatus"
    ]
    """<p>The current status of the S3 Table integration.</p>"""
    encryption: NotRequired["capo_observabilityadmin.types.encryption.Encryption"]
    """<p>The encryption configuration for the S3 Table integration.</p>"""
    destination_table_bucket_arn: NotRequired[
        "capo_observabilityadmin.types.resource_arn.ResourceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the S3 bucket used as the destination for the table data.</p>"""
    created_time_stamp: NotRequired["int"]
    """<p>The timestamp when the S3 Table integration was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetS3TableIntegrationOutput:
    out: GetS3TableIntegrationOutput = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("Status") is not None:
        import capo_observabilityadmin.types.integration_status

        out["status"] = (
            capo_observabilityadmin.types.integration_status._deserialize_json(
                data["Status"]
            )
        )
    if data.get("Encryption") is not None:
        import capo_observabilityadmin.types.encryption

        out["encryption"] = capo_observabilityadmin.types.encryption._deserialize_json(
            data["Encryption"]
        )
    if data.get("DestinationTableBucketArn") is not None:
        out["destination_table_bucket_arn"] = data["DestinationTableBucketArn"]
    if data.get("CreatedTimeStamp") is not None:
        out["created_time_stamp"] = data["CreatedTimeStamp"]
    return out
