"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#ExpressConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.config_parameter_list
    import capo_redshift_serverless.types.endpoint
    import capo_redshift_serverless.types.express_configuration_name
    import capo_redshift_serverless.types.logging_configuration_status


class ExpressConfiguration(TypedDict, closed=True):
    workgroup_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the default endpoint, in the form <code>arn:aws-partition:redshift-serverless:region:account-id:workgroup/express/express-default</code>.</p>"""
    workgroup_name: NotRequired[
        "capo_redshift_serverless.types.express_configuration_name.ExpressConfigurationName"
    ]
    """<p>The name of the default endpoint. The value is always <code>express-default</code>.</p>"""
    config_parameters: NotRequired[
        "capo_redshift_serverless.types.config_parameter_list.ConfigParameterList"
    ]
    """<p>An array of parameters that are set for Amazon Redshift Serverless with express configuration. The response includes default values for parameters that you haven't set. Query monitoring rule parameters such as <code>max_join_row_count</code> are not returned when they are not set or are set to <code>-1</code>. The exception is <code>max_query_execution_time</code>, which defaults to <code>14400</code>.</p>"""
    max_capacity: NotRequired["int"]
    """<p>The maximum capacity that Amazon Redshift Serverless with express configuration uses to serve queries, in Redshift Processing Units (RPUs). The response omits this field when no maximum capacity is set. In that case, capacity scales up to 512 RPUs.</p>"""
    endpoint: NotRequired["capo_redshift_serverless.types.endpoint.Endpoint"]
    """<p>The service-managed regional endpoint that you run queries against, in the form <code>express-default.express.region.redshift-serverless.amazonaws.com</code>. The port is always <code>5439</code>.</p>"""
    db_name: NotRequired["str"]
    """<p>The name of the database. The value is always <code>dev</code>.</p>"""
    logging_configuration: NotRequired[
        "capo_redshift_serverless.types.logging_configuration_status.LoggingConfigurationStatus"
    ]
    """<p>The logging configuration of Amazon Redshift Serverless with express configuration: the audit logs exported to Amazon CloudWatch and the status of publishing system tables to Amazon S3 Tables.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ExpressConfiguration) -> dict:
    out: dict = {}
    if "workgroup_arn" in value:
        out["workgroupArn"] = value["workgroup_arn"]
    if "workgroup_name" in value:
        out["workgroupName"] = value["workgroup_name"]
    if "config_parameters" in value:
        import capo_redshift_serverless.types.config_parameter_list

        out["configParameters"] = (
            capo_redshift_serverless.types.config_parameter_list.serialize_aws_json_1_1(
                value["config_parameters"]
            )
        )
    if "max_capacity" in value:
        out["maxCapacity"] = value["max_capacity"]
    if "endpoint" in value:
        import capo_redshift_serverless.types.endpoint

        out["endpoint"] = (
            capo_redshift_serverless.types.endpoint.serialize_aws_json_1_1(
                value["endpoint"]
            )
        )
    if "db_name" in value:
        out["dbName"] = value["db_name"]
    if "logging_configuration" in value:
        import capo_redshift_serverless.types.logging_configuration_status

        out["loggingConfiguration"] = (
            capo_redshift_serverless.types.logging_configuration_status.serialize_aws_json_1_1(
                value["logging_configuration"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> ExpressConfiguration:
    out: ExpressConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("workgroupArn") is not None:
        out["workgroup_arn"] = data["workgroupArn"]
    if data.get("workgroupName") is not None:
        out["workgroup_name"] = data["workgroupName"]
    if data.get("configParameters") is not None:
        import capo_redshift_serverless.types.config_parameter_list

        out["config_parameters"] = (
            capo_redshift_serverless.types.config_parameter_list.deserialize_aws_json_1_1(
                data["configParameters"]
            )
        )
    if data.get("maxCapacity") is not None:
        out["max_capacity"] = data["maxCapacity"]
    if data.get("endpoint") is not None:
        import capo_redshift_serverless.types.endpoint

        out["endpoint"] = (
            capo_redshift_serverless.types.endpoint.deserialize_aws_json_1_1(
                data["endpoint"]
            )
        )
    if data.get("dbName") is not None:
        out["db_name"] = data["dbName"]
    if data.get("loggingConfiguration") is not None:
        import capo_redshift_serverless.types.logging_configuration_status

        out["logging_configuration"] = (
            capo_redshift_serverless.types.logging_configuration_status.deserialize_aws_json_1_1(
                data["loggingConfiguration"]
            )
        )
    return out
