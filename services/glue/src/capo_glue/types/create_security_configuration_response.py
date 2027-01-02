"""Generated from Smithy shape ``com.amazonaws.glue#CreateSecurityConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.name_string
    import capo_glue.types.timestamp_value


class CreateSecurityConfigurationResponse(TypedDict, closed=True):
    name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name assigned to the new security configuration.</p>"""
    created_timestamp: NotRequired["capo_glue.types.timestamp_value.TimestampValue"]
    """<p>The time at which the new security configuration was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateSecurityConfigurationResponse:
    out: CreateSecurityConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("CreatedTimestamp") is not None:
        import capo_glue.types.timestamp_value

        out["created_timestamp"] = (
            capo_glue.types.timestamp_value._deserialize_aws_json_1_1(
                data["CreatedTimestamp"]
            )
        )
    return out
