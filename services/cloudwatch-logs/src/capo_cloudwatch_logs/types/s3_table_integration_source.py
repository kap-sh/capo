"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#S3TableIntegrationSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.data_source
    import capo_cloudwatch_logs.types.s3_table_integration_source_identifier
    import capo_cloudwatch_logs.types.s3_table_integration_source_status
    import capo_cloudwatch_logs.types.s3_table_integration_source_status_reason
    import capo_cloudwatch_logs.types.timestamp


class S3TableIntegrationSource(TypedDict, closed=True):
    identifier: NotRequired[
        "capo_cloudwatch_logs.types.s3_table_integration_source_identifier.S3TableIntegrationSourceIdentifier"
    ]
    """<p>The unique identifier for this data source association.</p>"""
    data_source: NotRequired["capo_cloudwatch_logs.types.data_source.DataSource"]
    """<p>The data source associated with the S3 Table Integration.</p>"""
    status: NotRequired[
        "capo_cloudwatch_logs.types.s3_table_integration_source_status.S3TableIntegrationSourceStatus"
    ]
    """<p>The current status of the data source association.</p>"""
    status_reason: NotRequired[
        "capo_cloudwatch_logs.types.s3_table_integration_source_status_reason.S3TableIntegrationSourceStatusReason"
    ]
    """<p>Additional information about the status of the data source association.</p>"""
    created_time_stamp: NotRequired["capo_cloudwatch_logs.types.timestamp.Timestamp"]
    """<p>The timestamp when the data source association was created.</p>"""
    parent_source_identifier: NotRequired[
        "capo_cloudwatch_logs.types.s3_table_integration_source_identifier.S3TableIntegrationSourceIdentifier"
    ]
    """<p>The identifier of the parent data source for this association.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> S3TableIntegrationSource:
    out: S3TableIntegrationSource = {}  # type: ignore[typeddict-item]
    if data.get("identifier") is not None:
        out["identifier"] = data["identifier"]
    if data.get("dataSource") is not None:
        import capo_cloudwatch_logs.types.data_source

        out["data_source"] = (
            capo_cloudwatch_logs.types.data_source._deserialize_aws_json_1_1(
                data["dataSource"]
            )
        )
    if data.get("status") is not None:
        import capo_cloudwatch_logs.types.s3_table_integration_source_status

        out["status"] = (
            capo_cloudwatch_logs.types.s3_table_integration_source_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    if data.get("createdTimeStamp") is not None:
        out["created_time_stamp"] = data["createdTimeStamp"]
    if data.get("parentSourceIdentifier") is not None:
        out["parent_source_identifier"] = data["parentSourceIdentifier"]
    return out
