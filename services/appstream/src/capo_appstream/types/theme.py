"""Generated from Smithy shape ``com.amazonaws.appstream#Theme``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.name
    import capo_appstream.types.string
    import capo_appstream.types.theme_footer_links
    import capo_appstream.types.theme_state
    import capo_appstream.types.theme_styling
    import capo_appstream.types.theme_title_text
    import capo_appstream.types.timestamp


class Theme(TypedDict, closed=True):
    stack_name: NotRequired["capo_appstream.types.name.Name"]
    """<p>The stack that has the custom branding theme.</p>"""
    state: NotRequired["capo_appstream.types.theme_state.ThemeState"]
    """<p>The state of the theme.</p>"""
    theme_title_text: NotRequired[
        "capo_appstream.types.theme_title_text.ThemeTitleText"
    ]
    """<p>The browser tab page title.</p>"""
    theme_styling: NotRequired["capo_appstream.types.theme_styling.ThemeStyling"]
    """<p>The color that is used for the website links, text, buttons, and catalog page background.</p>"""
    theme_footer_links: NotRequired[
        "capo_appstream.types.theme_footer_links.ThemeFooterLinks"
    ]
    """<p>The website links that display in the catalog page footer.</p>"""
    theme_organization_logo_url: NotRequired["capo_appstream.types.string.String"]
    """<p>The URL of the logo that displays in the catalog page header.</p>"""
    theme_favicon_url: NotRequired["capo_appstream.types.string.String"]
    """<p>The URL of the icon that displays at the top of a user's browser tab during streaming sessions.</p>"""
    created_time: NotRequired["capo_appstream.types.timestamp.Timestamp"]
    """<p>The time the theme was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Theme:
    out: Theme = {}  # type: ignore[typeddict-item]
    if data.get("StackName") is not None:
        out["stack_name"] = data["StackName"]
    if data.get("State") is not None:
        import capo_appstream.types.theme_state

        out["state"] = capo_appstream.types.theme_state._deserialize_aws_json_1_1(
            data["State"]
        )
    if data.get("ThemeTitleText") is not None:
        out["theme_title_text"] = data["ThemeTitleText"]
    if data.get("ThemeStyling") is not None:
        import capo_appstream.types.theme_styling

        out["theme_styling"] = (
            capo_appstream.types.theme_styling._deserialize_aws_json_1_1(
                data["ThemeStyling"]
            )
        )
    if data.get("ThemeFooterLinks") is not None:
        import capo_appstream.types.theme_footer_links

        out["theme_footer_links"] = (
            capo_appstream.types.theme_footer_links._deserialize_aws_json_1_1(
                data["ThemeFooterLinks"]
            )
        )
    if data.get("ThemeOrganizationLogoURL") is not None:
        out["theme_organization_logo_url"] = data["ThemeOrganizationLogoURL"]
    if data.get("ThemeFaviconURL") is not None:
        out["theme_favicon_url"] = data["ThemeFaviconURL"]
    if data.get("CreatedTime") is not None:
        import capo_appstream.types.timestamp

        out["created_time"] = capo_appstream.types.timestamp._deserialize_aws_json_1_1(
            data["CreatedTime"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> Theme:
    out: Theme = {}  # type: ignore[typeddict-item]
    if data.get("StackName") is not None:
        out["stack_name"] = data["StackName"]
    if data.get("State") is not None:
        import capo_appstream.types.theme_state

        out["state"] = capo_appstream.types.theme_state._deserialize_cbor(data["State"])
    if data.get("ThemeTitleText") is not None:
        out["theme_title_text"] = data["ThemeTitleText"]
    if data.get("ThemeStyling") is not None:
        import capo_appstream.types.theme_styling

        out["theme_styling"] = capo_appstream.types.theme_styling._deserialize_cbor(
            data["ThemeStyling"]
        )
    if data.get("ThemeFooterLinks") is not None:
        import capo_appstream.types.theme_footer_links

        out["theme_footer_links"] = (
            capo_appstream.types.theme_footer_links._deserialize_cbor(
                data["ThemeFooterLinks"]
            )
        )
    if data.get("ThemeOrganizationLogoURL") is not None:
        out["theme_organization_logo_url"] = data["ThemeOrganizationLogoURL"]
    if data.get("ThemeFaviconURL") is not None:
        out["theme_favicon_url"] = data["ThemeFaviconURL"]
    if data.get("CreatedTime") is not None:
        import capo_appstream.types.timestamp

        out["created_time"] = capo_appstream.types.timestamp._deserialize_cbor(
            data["CreatedTime"]
        )
    return out
