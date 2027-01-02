"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateThemeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.resource_permission_list
    import capo_quicksight.types.short_restrictive_resource_id
    import capo_quicksight.types.tag_list
    import capo_quicksight.types.theme_configuration
    import capo_quicksight.types.theme_name
    import capo_quicksight.types.version_description


class CreateThemeRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account where you want to store the new theme. </p>"""
    theme_id: (
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    )
    """<p>An ID for the theme that you want to create. The theme ID is unique per Amazon Web Services Region in each Amazon Web Services account.</p>"""
    name: "capo_quicksight.types.theme_name.ThemeName"
    """<p>A display name for the theme.</p>"""
    base_theme_id: (
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    )
    """<p>The ID of the theme that a custom theme will inherit from. All themes inherit from one of the starting themes defined by Amazon Quick Sight. For a list of the starting themes, use <code>ListThemes</code> or choose <b>Themes</b> from within an analysis. </p>"""
    version_description: NotRequired[
        "capo_quicksight.types.version_description.VersionDescription"
    ]
    """<p>A description of the first version of the theme that you're creating. Every time <code>UpdateTheme</code> is called, a new version is created. Each version of the theme has a description of the version in the <code>VersionDescription</code> field.</p>"""
    configuration: "capo_quicksight.types.theme_configuration.ThemeConfiguration"
    """<p>The theme configuration, which contains the theme display properties.</p>"""
    permissions: NotRequired[
        "capo_quicksight.types.resource_permission_list.ResourcePermissionList"
    ]
    """<p>A valid grouping of resource permissions to apply to the new theme. </p>"""
    tags: NotRequired["capo_quicksight.types.tag_list.TagList"]
    """<p>A map of the key-value pairs for the resource tag or tags that you want to add to the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateThemeRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    out["BaseThemeId"] = value["base_theme_id"]
    if "version_description" in value:
        out["VersionDescription"] = value["version_description"]
    import capo_quicksight.types.theme_configuration

    out["Configuration"] = capo_quicksight.types.theme_configuration._serialize_json(
        value["configuration"]
    )
    if "permissions" in value:
        import capo_quicksight.types.resource_permission_list

        out["Permissions"] = (
            capo_quicksight.types.resource_permission_list._serialize_json(
                value["permissions"]
            )
        )
    if "tags" in value:
        import capo_quicksight.types.tag_list

        out["Tags"] = capo_quicksight.types.tag_list._serialize_json(value["tags"])
    return out
