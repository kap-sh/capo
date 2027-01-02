"""Generated from Smithy shape ``com.amazonaws.apiportal#CustomColors``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.color


class CustomColors(TypedDict, closed=True):
    background_color: "capo_apiportal.types.color.Color"
    """The page background color."""
    navigation_color: "capo_apiportal.types.color.Color"
    """The navigation pane color."""
    header_color: "capo_apiportal.types.color.Color"
    """The header color."""
    text_color: "capo_apiportal.types.color.Color"
    """The text color."""
    accent_color: "capo_apiportal.types.color.Color"
    """The color of links, buttons, and other highlighted elements."""
    error_validation_color: "capo_apiportal.types.color.Color"
    """The color of error and validation messages."""


# --- restJson1 ser/de ---
def _serialize_json(value: CustomColors) -> dict:
    out: dict = {}
    out["backgroundColor"] = value["background_color"]
    out["navigationColor"] = value["navigation_color"]
    out["headerColor"] = value["header_color"]
    out["textColor"] = value["text_color"]
    out["accentColor"] = value["accent_color"]
    out["errorValidationColor"] = value["error_validation_color"]
    return out


def _deserialize_json(data: dict) -> CustomColors:
    out: CustomColors = {}  # type: ignore[typeddict-item]
    if data.get("backgroundColor") is not None:
        out["background_color"] = data["backgroundColor"]
    else:
        out["background_color"] = ""
    if data.get("navigationColor") is not None:
        out["navigation_color"] = data["navigationColor"]
    else:
        out["navigation_color"] = ""
    if data.get("headerColor") is not None:
        out["header_color"] = data["headerColor"]
    else:
        out["header_color"] = ""
    if data.get("textColor") is not None:
        out["text_color"] = data["textColor"]
    else:
        out["text_color"] = ""
    if data.get("accentColor") is not None:
        out["accent_color"] = data["accentColor"]
    else:
        out["accent_color"] = ""
    if data.get("errorValidationColor") is not None:
        out["error_validation_color"] = data["errorValidationColor"]
    else:
        out["error_validation_color"] = ""
    return out
