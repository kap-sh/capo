"""Generated from Smithy shape ``com.amazonaws.glue#GetUsageProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.description_string
    import capo_glue.types.name_string
    import capo_glue.types.profile_configuration
    import capo_glue.types.timestamp_value


class GetUsageProfileResponse(TypedDict, closed=True):
    name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name of the usage profile.</p>"""
    description: NotRequired["capo_glue.types.description_string.DescriptionString"]
    """<p>A description of the usage profile.</p>"""
    configuration: NotRequired[
        "capo_glue.types.profile_configuration.ProfileConfiguration"
    ]
    """<p>A <code>ProfileConfiguration</code> object specifying the job and session values for the profile.</p>"""
    created_on: NotRequired["capo_glue.types.timestamp_value.TimestampValue"]
    """<p>The date and time when the usage profile was created.</p>"""
    last_modified_on: NotRequired["capo_glue.types.timestamp_value.TimestampValue"]
    """<p>The date and time when the usage profile was last modified.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetUsageProfileResponse:
    out: GetUsageProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Configuration") is not None:
        import capo_glue.types.profile_configuration

        out["configuration"] = (
            capo_glue.types.profile_configuration._deserialize_aws_json_1_1(
                data["Configuration"]
            )
        )
    if data.get("CreatedOn") is not None:
        import capo_glue.types.timestamp_value

        out["created_on"] = capo_glue.types.timestamp_value._deserialize_aws_json_1_1(
            data["CreatedOn"]
        )
    if data.get("LastModifiedOn") is not None:
        import capo_glue.types.timestamp_value

        out["last_modified_on"] = (
            capo_glue.types.timestamp_value._deserialize_aws_json_1_1(
                data["LastModifiedOn"]
            )
        )
    return out
