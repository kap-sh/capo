"""Generated from Smithy shape ``com.amazonaws.quicksight#Theme``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.short_restrictive_resource_id
    import capo_quicksight.types.theme_name
    import capo_quicksight.types.theme_type
    import capo_quicksight.types.theme_version
    import capo_quicksight.types.timestamp


class Theme(TypedDict, closed=True):
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the theme.</p>"""
    name: NotRequired["capo_quicksight.types.theme_name.ThemeName"]
    """<p>The name that the user gives to the theme.</p>"""
    theme_id: NotRequired[
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    ]
    """<p>The identifier that the user gives to the theme.</p>"""
    version: NotRequired["capo_quicksight.types.theme_version.ThemeVersion"]
    created_time: NotRequired["capo_quicksight.types.timestamp.Timestamp"]
    """<p>The date and time that the theme was created.</p>"""
    last_updated_time: NotRequired["capo_quicksight.types.timestamp.Timestamp"]
    """<p>The date and time that the theme was last updated.</p>"""
    type: NotRequired["capo_quicksight.types.theme_type.ThemeType"]
    """<p>The type of theme, based on how it was created. Valid values include: <code>QUICKSIGHT</code> and <code>CUSTOM</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Theme:
    out: Theme = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("ThemeId") is not None:
        out["theme_id"] = data["ThemeId"]
    if data.get("Version") is not None:
        import capo_quicksight.types.theme_version

        out["version"] = capo_quicksight.types.theme_version._deserialize_json(
            data["Version"]
        )
    if data.get("CreatedTime") is not None:
        import capo_quicksight.types.timestamp

        out["created_time"] = capo_quicksight.types.timestamp._deserialize_json(
            data["CreatedTime"]
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_quicksight.types.timestamp

        out["last_updated_time"] = capo_quicksight.types.timestamp._deserialize_json(
            data["LastUpdatedTime"]
        )
    if data.get("Type") is not None:
        import capo_quicksight.types.theme_type

        out["type"] = capo_quicksight.types.theme_type._deserialize_json(data["Type"])
    return out
