"""Generated from Smithy shape ``com.amazonaws.wellarchitected#SendAgentOrganizationalReportDataToS3Request``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.organizational_report_format
    import capo_wellarchitected.types.s3_bucket_arn
    import capo_wellarchitected.types.s3_object_key
    import capo_wellarchitected.types.uuid


class SendAgentOrganizationalReportDataToS3Request(TypedDict, closed=True):
    report_id: "capo_wellarchitected.types.uuid.UUID"
    """<p>Identifier of the report whose data is being delivered.</p>"""
    format: "capo_wellarchitected.types.organizational_report_format.OrganizationalReportFormat"
    """<p>Format of the delivered artifact (CSV, JSON, or PARQUET).</p>"""
    bucket_arn: "capo_wellarchitected.types.s3_bucket_arn.S3BucketArn"
    """<p>ARN of the caller-owned S3 bucket that will receive the artifact.</p>"""
    object_key: "capo_wellarchitected.types.s3_object_key.S3ObjectKey"
    """<p>S3 object key under bucketArn where the artifact will be written.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SendAgentOrganizationalReportDataToS3Request) -> dict:
    out: dict = {}
    import capo_wellarchitected.types.organizational_report_format

    out["format"] = (
        capo_wellarchitected.types.organizational_report_format._serialize_json(
            value["format"]
        )
    )
    out["bucketArn"] = value["bucket_arn"]
    out["objectKey"] = value["object_key"]
    return out
