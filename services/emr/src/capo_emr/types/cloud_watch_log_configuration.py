"""Generated from Smithy shape ``com.amazonaws.emr#CloudWatchLogConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.boolean
    import capo_emr.types.log_types_map
    import capo_emr.types.xml_string


class CloudWatchLogConfiguration(TypedDict, closed=True):
    enabled: NotRequired["capo_emr.types.boolean.Boolean"]
    """<p>Specifies if CloudWatch logging is enabled.</p>"""
    log_group_name: NotRequired["capo_emr.types.xml_string.XmlString"]
    """<p>The name of the CloudWatch log group where logs are published.</p>"""
    log_stream_name_prefix: NotRequired["capo_emr.types.xml_string.XmlString"]
    """<p>The prefix of the log stream name.</p>"""
    encryption_key_arn: NotRequired["capo_emr.types.xml_string.XmlString"]
    """<p>The ARN of the encryption key used to encrypt the logs.</p>"""
    log_types: NotRequired["capo_emr.types.log_types_map.LogTypesMap"]
    """<p>A map of log types to file names for publishing logs to the standard output or standard error streams for CloudWatch. Valid log types include STEP_LOGS, SPARK_DRIVER, and SPARK_EXECUTOR. Valid file names for each type include STDOUT and STDERR.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CloudWatchLogConfiguration) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["Enabled"] = value["enabled"]
    if "log_group_name" in value:
        out["LogGroupName"] = value["log_group_name"]
    if "log_stream_name_prefix" in value:
        out["LogStreamNamePrefix"] = value["log_stream_name_prefix"]
    if "encryption_key_arn" in value:
        out["EncryptionKeyArn"] = value["encryption_key_arn"]
    if "log_types" in value:
        import capo_emr.types.log_types_map

        out["LogTypes"] = capo_emr.types.log_types_map._serialize_aws_json_1_1(
            value["log_types"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> CloudWatchLogConfiguration:
    out: CloudWatchLogConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    if data.get("LogGroupName") is not None:
        out["log_group_name"] = data["LogGroupName"]
    if data.get("LogStreamNamePrefix") is not None:
        out["log_stream_name_prefix"] = data["LogStreamNamePrefix"]
    if data.get("EncryptionKeyArn") is not None:
        out["encryption_key_arn"] = data["EncryptionKeyArn"]
    if data.get("LogTypes") is not None:
        import capo_emr.types.log_types_map

        out["log_types"] = capo_emr.types.log_types_map._deserialize_aws_json_1_1(
            data["LogTypes"]
        )
    return out
