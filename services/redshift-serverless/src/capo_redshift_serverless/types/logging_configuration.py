"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#LoggingConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.express_s3_table_granularity
    import capo_redshift_serverless.types.kms_key_id
    import capo_redshift_serverless.types.log_destination_type
    import capo_redshift_serverless.types.log_export_list
    import capo_redshift_serverless.types.s3_table_action
    import capo_redshift_serverless.types.s3_table_name_list


class LoggingConfiguration(TypedDict, closed=True):
    log_exports: NotRequired[
        "capo_redshift_serverless.types.log_export_list.LogExportList"
    ]
    """<p>The types of logs to export to Amazon CloudWatch. Available export types are <code>userlog</code>, <code>connectionlog</code>, and <code>useractivitylog</code>. Specify an empty list to stop exporting logs. Required when <code>logDestinationType</code> is <code>cloudwatch</code> or omitted. Can't be specified when <code>logDestinationType</code> is <code>s3table</code>.</p>"""
    log_destination_type: NotRequired[
        "capo_redshift_serverless.types.log_destination_type.LogDestinationType"
    ]
    """<p>The destination for the log data. Valid values:</p> <ul> <li> <p> <code>cloudwatch</code> - Exports audit logs to Amazon CloudWatch. This is the default.</p> </li> <li> <p> <code>s3table</code> - Publishes system tables to Amazon S3 Tables.</p> </li> </ul>"""
    s3_table_action: NotRequired[
        "capo_redshift_serverless.types.s3_table_action.S3TableAction"
    ]
    """<p>Whether to enable or disable publishing system tables to Amazon S3 Tables. Valid values are <code>Enable</code> and <code>Disable</code>, and they are case-sensitive. When omitted, defaults to <code>Enable</code>. Valid only when <code>logDestinationType</code> is <code>s3table</code>.</p>"""
    s3_table_names: NotRequired[
        "capo_redshift_serverless.types.s3_table_name_list.S3TableNameList"
    ]
    """<p>The system tables to publish (on enable) or to stop publishing (on disable). Each value is either a system table view name that begins with <code>sys_</code> or the keyword <code>all</code>, in lowercase. Omitting this field, passing an empty list, or including <code>all</code> each select every current and future system table. Each name must be 1-128 characters, and the list can contain up to 256 names. Valid only when <code>logDestinationType</code> is <code>s3table</code>.</p>"""
    s3_table_kms_key_id: NotRequired[
        "capo_redshift_serverless.types.kms_key_id.KmsKeyId"
    ]
    """<p>The identifier of the Key Management Service key used to encrypt the published Amazon S3 Tables data. When omitted, the data is encrypted with SSE-S3 (Amazon S3 managed keys). Valid only when <code>logDestinationType</code> is <code>s3table</code>.</p>"""
    s3_table_granularity: NotRequired[
        "capo_redshift_serverless.types.express_s3_table_granularity.ExpressS3TableGranularity"
    ]
    """<p>The scope of the Amazon S3 Tables destination. Valid only when <code>logDestinationType</code> is <code>s3table</code>. Valid values are case-sensitive:</p> <ul> <li> <p> <code>workgroup</code> - Scopes the published tables to Amazon Redshift Serverless with express configuration. This is the default.</p> </li> <li> <p> <code>account</code> - Scopes the published tables to the Amazon Web Services account.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: LoggingConfiguration) -> dict:
    out: dict = {}
    if "log_exports" in value:
        import capo_redshift_serverless.types.log_export_list

        out["logExports"] = (
            capo_redshift_serverless.types.log_export_list.serialize_aws_json_1_1(
                value["log_exports"]
            )
        )
    if "log_destination_type" in value:
        out["logDestinationType"] = value["log_destination_type"]
    if "s3_table_action" in value:
        out["s3TableAction"] = value["s3_table_action"]
    if "s3_table_names" in value:
        import capo_redshift_serverless.types.s3_table_name_list

        out["s3TableNames"] = (
            capo_redshift_serverless.types.s3_table_name_list.serialize_aws_json_1_1(
                value["s3_table_names"]
            )
        )
    if "s3_table_kms_key_id" in value:
        out["s3TableKmsKeyId"] = value["s3_table_kms_key_id"]
    if "s3_table_granularity" in value:
        out["s3TableGranularity"] = value["s3_table_granularity"]
    return out


def deserialize_aws_json_1_1(data: dict) -> LoggingConfiguration:
    out: LoggingConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("logExports") is not None:
        import capo_redshift_serverless.types.log_export_list

        out["log_exports"] = (
            capo_redshift_serverless.types.log_export_list.deserialize_aws_json_1_1(
                data["logExports"]
            )
        )
    if data.get("logDestinationType") is not None:
        out["log_destination_type"] = data["logDestinationType"]
    if data.get("s3TableAction") is not None:
        out["s3_table_action"] = data["s3TableAction"]
    if data.get("s3TableNames") is not None:
        import capo_redshift_serverless.types.s3_table_name_list

        out["s3_table_names"] = (
            capo_redshift_serverless.types.s3_table_name_list.deserialize_aws_json_1_1(
                data["s3TableNames"]
            )
        )
    if data.get("s3TableKmsKeyId") is not None:
        out["s3_table_kms_key_id"] = data["s3TableKmsKeyId"]
    if data.get("s3TableGranularity") is not None:
        out["s3_table_granularity"] = data["s3TableGranularity"]
    return out
