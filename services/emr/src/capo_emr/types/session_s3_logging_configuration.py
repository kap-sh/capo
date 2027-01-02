"""Generated from Smithy shape ``com.amazonaws.emr#SessionS3LoggingConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.boolean
    import capo_emr.types.log_types_map
    import capo_emr.types.xml_string


class SessionS3LoggingConfiguration(TypedDict, closed=True):
    enabled: NotRequired["capo_emr.types.boolean.Boolean"]
    """<p>Whether Amazon S3 logging is enabled for the session.</p>"""
    log_uri: NotRequired["capo_emr.types.xml_string.XmlString"]
    """<p>The Amazon S3 destination URI where session logs are published.</p>"""
    encryption_key_arn: NotRequired["capo_emr.types.xml_string.XmlString"]
    """<p>The Amazon Resource Name (ARN) of the KMS key used to encrypt logs published to Amazon S3.</p>"""
    log_types: NotRequired["capo_emr.types.log_types_map.LogTypesMap"]
    """<p>A map of log component names (for example, <code>SPARK_DRIVER</code>, <code>SPARK_EXECUTOR</code>) to the list of log types to publish for that component (for example, <code>stdout</code>, <code>stderr</code>).</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SessionS3LoggingConfiguration) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["Enabled"] = value["enabled"]
    if "log_uri" in value:
        out["LogUri"] = value["log_uri"]
    if "encryption_key_arn" in value:
        out["EncryptionKeyArn"] = value["encryption_key_arn"]
    if "log_types" in value:
        import capo_emr.types.log_types_map

        out["LogTypes"] = capo_emr.types.log_types_map._serialize_aws_json_1_1(
            value["log_types"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> SessionS3LoggingConfiguration:
    out: SessionS3LoggingConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    if data.get("LogUri") is not None:
        out["log_uri"] = data["LogUri"]
    if data.get("EncryptionKeyArn") is not None:
        out["encryption_key_arn"] = data["EncryptionKeyArn"]
    if data.get("LogTypes") is not None:
        import capo_emr.types.log_types_map

        out["log_types"] = capo_emr.types.log_types_map._deserialize_aws_json_1_1(
            data["LogTypes"]
        )
    return out
