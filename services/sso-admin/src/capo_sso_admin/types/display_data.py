"""Generated from Smithy shape ``com.amazonaws.ssoadmin#DisplayData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.description
    import capo_sso_admin.types.icon_url
    import capo_sso_admin.types.name


class DisplayData(TypedDict, closed=True):
    display_name: NotRequired["capo_sso_admin.types.name.Name"]
    """<p>The name of the application provider that appears in the portal.</p>"""
    icon_url: NotRequired["capo_sso_admin.types.icon_url.IconUrl"]
    """<p>A URL that points to an icon that represents the application provider.</p>"""
    description: NotRequired["capo_sso_admin.types.description.Description"]
    """<p>The description of the application provider that appears in the portal.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DisplayData:
    out: DisplayData = {}  # type: ignore[typeddict-item]
    if data.get("DisplayName") is not None:
        out["display_name"] = data["DisplayName"]
    if data.get("IconUrl") is not None:
        out["icon_url"] = data["IconUrl"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    return out
