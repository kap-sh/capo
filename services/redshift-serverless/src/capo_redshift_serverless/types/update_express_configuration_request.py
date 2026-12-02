"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#UpdateExpressConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.config_parameter_list
    import capo_redshift_serverless.types.logging_configuration


class UpdateExpressConfigurationRequest(TypedDict, closed=True):
    config_parameters: NotRequired[
        "capo_redshift_serverless.types.config_parameter_list.ConfigParameterList"
    ]
    """<p>An array of parameters to set for advanced control over a database. The update merges with the current parameters: a parameter that you leave out of the request keeps its current value. You can set the following parameters:</p> <ul> <li> <p> <code>datestyle</code>, <code>enable_case_sensitive_identifier</code>, <code>enable_large_strings_opt_in</code>, <code>enable_user_activity_logging</code>, <code>query_group</code>, <code>search_path</code>, and <code>use_fips_ssl</code>.</p> </li> <li> <p>Query monitoring rules. To remove a rule, set its value to <code>-1</code>. Setting <code>max_query_execution_time</code> to <code>-1</code> also removes its default limit. The rules and their valid ranges are as follows:</p> <ul> <li> <p> <code>max_io_skew</code> – 0–99</p> </li> <li> <p> <code>max_join_row_count</code> – 0–999,999,999,999,999</p> </li> <li> <p> <code>max_nested_loop_join_row_count</code> – 0–999,999,999,999,999</p> </li> <li> <p> <code>max_query_blocks_read</code> – 0–1,048,575 (1 MB blocks)</p> </li> <li> <p> <code>max_query_execution_time</code> – 0–86,399 seconds (default <code>14400</code>)</p> </li> <li> <p> <code>max_query_queue_time</code> – 0–86,399 seconds</p> </li> <li> <p> <code>max_query_temp_blocks_to_disk</code> – 0–319,815,679 (1 MB blocks)</p> </li> <li> <p> <code>max_return_row_count</code> – 0–999,999,999,999,999</p> </li> <li> <p> <code>max_scan_row_count</code> – 0–999,999,999,999,999</p> </li> </ul> </li> </ul> <p>The following parameters, which Amazon Redshift Serverless supports, aren't supported on the express configuration: <code>wlm_json_configuration</code>, <code>require_ssl</code>, <code>max_query_cpu_time</code>, <code>max_query_cpu_usage_percent</code>, and <code>max_cpu_skew</code>. TLS is always required.</p>"""
    max_capacity: NotRequired["int"]
    """<p>The maximum capacity that Amazon Redshift Serverless with express configuration uses to serve queries, in Redshift Processing Units (RPUs). Valid values are 64–1024, in multiples of 8. To remove a previously set maximum capacity, specify <code>-1</code>. Without a maximum capacity, capacity scales up to 512 RPUs.</p>"""
    logging_configuration: NotRequired[
        "capo_redshift_serverless.types.logging_configuration.LoggingConfiguration"
    ]
    """<p>The logging configuration to update: either the audit logs exported to Amazon CloudWatch, or publishing system tables to Amazon S3 Tables. You can change only one of the two in a single request.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateExpressConfigurationRequest) -> dict:
    out: dict = {}
    if "config_parameters" in value:
        import capo_redshift_serverless.types.config_parameter_list

        out["configParameters"] = (
            capo_redshift_serverless.types.config_parameter_list.serialize_aws_json_1_1(
                value["config_parameters"]
            )
        )
    if "max_capacity" in value:
        out["maxCapacity"] = value["max_capacity"]
    if "logging_configuration" in value:
        import capo_redshift_serverless.types.logging_configuration

        out["loggingConfiguration"] = (
            capo_redshift_serverless.types.logging_configuration.serialize_aws_json_1_1(
                value["logging_configuration"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateExpressConfigurationRequest:
    out: UpdateExpressConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("configParameters") is not None:
        import capo_redshift_serverless.types.config_parameter_list

        out["config_parameters"] = (
            capo_redshift_serverless.types.config_parameter_list.deserialize_aws_json_1_1(
                data["configParameters"]
            )
        )
    if data.get("maxCapacity") is not None:
        out["max_capacity"] = data["maxCapacity"]
    if data.get("loggingConfiguration") is not None:
        import capo_redshift_serverless.types.logging_configuration

        out["logging_configuration"] = (
            capo_redshift_serverless.types.logging_configuration.deserialize_aws_json_1_1(
                data["loggingConfiguration"]
            )
        )
    return out
