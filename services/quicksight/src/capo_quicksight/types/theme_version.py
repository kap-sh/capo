"""Generated from Smithy shape ``com.amazonaws.quicksight#ThemeVersion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.resource_status
    import capo_quicksight.types.short_restrictive_resource_id
    import capo_quicksight.types.theme_configuration
    import capo_quicksight.types.theme_error_list
    import capo_quicksight.types.timestamp
    import capo_quicksight.types.version_description
    import capo_quicksight.types.version_number


class ThemeVersion(TypedDict, closed=True):
    version_number: NotRequired["capo_quicksight.types.version_number.VersionNumber"]
    """<p>The version number of the theme.</p>"""
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    description: NotRequired[
        "capo_quicksight.types.version_description.VersionDescription"
    ]
    """<p>The description of the theme.</p>"""
    base_theme_id: NotRequired[
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    ]
    """<p>The Quick Sight-defined ID of the theme that a custom theme inherits from. All themes initially inherit from a default Quick Sight theme.</p>"""
    created_time: NotRequired["capo_quicksight.types.timestamp.Timestamp"]
    """<p>The date and time that this theme version was created.</p>"""
    configuration: NotRequired[
        "capo_quicksight.types.theme_configuration.ThemeConfiguration"
    ]
    """<p>The theme configuration, which contains all the theme display properties.</p>"""
    errors: NotRequired["capo_quicksight.types.theme_error_list.ThemeErrorList"]
    """<p>Errors associated with the theme.</p>"""
    status: NotRequired["capo_quicksight.types.resource_status.ResourceStatus"]
    """<p>The status of the theme version.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ThemeVersion:
    out: ThemeVersion = {}  # type: ignore[typeddict-item]
    if data.get("VersionNumber") is not None:
        out["version_number"] = data["VersionNumber"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("BaseThemeId") is not None:
        out["base_theme_id"] = data["BaseThemeId"]
    if data.get("CreatedTime") is not None:
        import capo_quicksight.types.timestamp

        out["created_time"] = capo_quicksight.types.timestamp._deserialize_json(
            data["CreatedTime"]
        )
    if data.get("Configuration") is not None:
        import capo_quicksight.types.theme_configuration

        out["configuration"] = (
            capo_quicksight.types.theme_configuration._deserialize_json(
                data["Configuration"]
            )
        )
    if data.get("Errors") is not None:
        import capo_quicksight.types.theme_error_list

        out["errors"] = capo_quicksight.types.theme_error_list._deserialize_json(
            data["Errors"]
        )
    if data.get("Status") is not None:
        import capo_quicksight.types.resource_status

        out["status"] = capo_quicksight.types.resource_status._deserialize_json(
            data["Status"]
        )
    return out
