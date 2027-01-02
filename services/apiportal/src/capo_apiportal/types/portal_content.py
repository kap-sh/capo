"""Generated from Smithy shape ``com.amazonaws.apiportal#PortalContent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_apiportal.errors import DeserializationError

if TYPE_CHECKING:
    import capo_apiportal.types.portal_description
    import capo_apiportal.types.portal_name
    import capo_apiportal.types.portal_theme


class PortalContent(TypedDict, closed=True):
    display_name: "capo_apiportal.types.portal_name.PortalName"
    """The name shown in the portal, from 3 to 255 characters."""
    description: NotRequired[
        "capo_apiportal.types.portal_description.PortalDescription"
    ]
    """A description of the portal, up to 1024 characters."""
    theme: "capo_apiportal.types.portal_theme.PortalTheme"
    """The colors and logo of the portal."""


# --- restJson1 ser/de ---
def _serialize_json(value: PortalContent) -> dict:
    out: dict = {}
    out["displayName"] = value["display_name"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_apiportal.types.portal_theme

    out["theme"] = capo_apiportal.types.portal_theme._serialize_json(value["theme"])
    return out


def _deserialize_json(data: dict) -> PortalContent:
    out: PortalContent = {}  # type: ignore[typeddict-item]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    else:
        out["display_name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("theme") is not None:
        import capo_apiportal.types.portal_theme

        out["theme"] = capo_apiportal.types.portal_theme._deserialize_json(
            data["theme"]
        )
    else:
        raise DeserializationError("PortalContent.theme required")
    return out
