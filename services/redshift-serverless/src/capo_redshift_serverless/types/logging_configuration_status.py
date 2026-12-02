"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#LoggingConfigurationStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.express_s3_table_publish_status
    import capo_redshift_serverless.types.log_export_list


class LoggingConfigurationStatus(TypedDict, closed=True):
    log_exports: NotRequired[
        "capo_redshift_serverless.types.log_export_list.LogExportList"
    ]
    """<p>The types of logs exported to Amazon CloudWatch for Amazon Redshift Serverless with express configuration. An empty list means no logs are exported.</p>"""
    s3_table_publish_status: NotRequired[
        "capo_redshift_serverless.types.express_s3_table_publish_status.ExpressS3TablePublishStatus"
    ]
    """<p>The current status of publishing system tables to Amazon S3 Tables. This field is present only when publishing to S3 Tables is configured. An <code>UpdateExpressConfiguration</code> response includes it only when the request enables publishing to S3 Tables. To read the status after any other update, call <code>GetExpressConfiguration</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: LoggingConfigurationStatus) -> dict:
    out: dict = {}
    if "log_exports" in value:
        import capo_redshift_serverless.types.log_export_list

        out["logExports"] = (
            capo_redshift_serverless.types.log_export_list.serialize_aws_json_1_1(
                value["log_exports"]
            )
        )
    if "s3_table_publish_status" in value:
        import capo_redshift_serverless.types.express_s3_table_publish_status

        out["s3TablePublishStatus"] = (
            capo_redshift_serverless.types.express_s3_table_publish_status.serialize_aws_json_1_1(
                value["s3_table_publish_status"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> LoggingConfigurationStatus:
    out: LoggingConfigurationStatus = {}  # type: ignore[typeddict-item]
    if data.get("logExports") is not None:
        import capo_redshift_serverless.types.log_export_list

        out["log_exports"] = (
            capo_redshift_serverless.types.log_export_list.deserialize_aws_json_1_1(
                data["logExports"]
            )
        )
    if data.get("s3TablePublishStatus") is not None:
        import capo_redshift_serverless.types.express_s3_table_publish_status

        out["s3_table_publish_status"] = (
            capo_redshift_serverless.types.express_s3_table_publish_status.deserialize_aws_json_1_1(
                data["s3TablePublishStatus"]
            )
        )
    return out
