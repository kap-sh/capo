"""Generated from Smithy shape ``com.amazonaws.ec2#CreateCapacityManagerDataExportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.output_format
    import capo_ec2.types.schedule
    import capo_ec2.types.string
    import capo_ec2.types.tag_specification_list


class CreateCapacityManagerDataExportRequest(TypedDict, closed=True):
    s3_bucket_name: NotRequired["capo_ec2.types.string.String"]
    """<p> The name of the S3 bucket where the capacity data export files will be delivered. The bucket must exist and you must have write permissions to it. </p>"""
    s3_bucket_prefix: NotRequired["capo_ec2.types.string.String"]
    """<p> The S3 key prefix for the exported data files. This allows you to organize exports in a specific folder structure within your bucket. If not specified, files are placed at the bucket root. </p>"""
    schedule: NotRequired["capo_ec2.types.schedule.Schedule"]
    """<p> The frequency at which data exports are generated. </p>"""
    output_format: NotRequired["capo_ec2.types.output_format.OutputFormat"]
    """<p> The file format for the exported data. Parquet format is recommended for large datasets and better compression. </p>"""
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p> Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see Ensure Idempotency. </p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p> Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>. </p>"""
    tag_specifications: NotRequired[
        "capo_ec2.types.tag_specification_list.TagSpecificationList"
    ]
    """<p> The tags to apply to the data export configuration. You can tag the export for organization and cost tracking purposes. </p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreateCapacityManagerDataExportRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "s3_bucket_name" in value:
        pairs.append((f"{key_prefix}S3BucketName", str(value["s3_bucket_name"])))
    if "s3_bucket_prefix" in value:
        pairs.append((f"{key_prefix}S3BucketPrefix", str(value["s3_bucket_prefix"])))
    if "schedule" in value:
        import capo_ec2.types.schedule

        capo_ec2.types.schedule._serialize_ec2_query(
            value["schedule"], pairs, f"{key_prefix}Schedule"
        )
    if "output_format" in value:
        import capo_ec2.types.output_format

        capo_ec2.types.output_format._serialize_ec2_query(
            value["output_format"], pairs, f"{key_prefix}OutputFormat"
        )
    if "client_token" in value:
        pairs.append((f"{key_prefix}ClientToken", str(value["client_token"])))
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "tag_specifications" in value:
        import capo_ec2.types.tag_specification_list

        capo_ec2.types.tag_specification_list._serialize_ec2_query(
            value["tag_specifications"], pairs, f"{key_prefix}TagSpecification"
        )
