"""Generated from Smithy shape ``com.amazonaws.glue#SecurityConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.encryption_configuration
    import capo_glue.types.name_string
    import capo_glue.types.timestamp_value


class SecurityConfiguration(TypedDict, closed=True):
    name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name of the security configuration.</p>"""
    created_time_stamp: NotRequired["capo_glue.types.timestamp_value.TimestampValue"]
    """<p>The time at which this security configuration was created.</p>"""
    encryption_configuration: NotRequired[
        "capo_glue.types.encryption_configuration.EncryptionConfiguration"
    ]
    """<p>The encryption configuration associated with this security configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SecurityConfiguration:
    out: SecurityConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("CreatedTimeStamp") is not None:
        import capo_glue.types.timestamp_value

        out["created_time_stamp"] = (
            capo_glue.types.timestamp_value._deserialize_aws_json_1_1(
                data["CreatedTimeStamp"]
            )
        )
    if data.get("EncryptionConfiguration") is not None:
        import capo_glue.types.encryption_configuration

        out["encryption_configuration"] = (
            capo_glue.types.encryption_configuration._deserialize_aws_json_1_1(
                data["EncryptionConfiguration"]
            )
        )
    return out
