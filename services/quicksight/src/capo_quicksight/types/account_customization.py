"""Generated from Smithy shape ``com.amazonaws.quicksight#AccountCustomization``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn


class AccountCustomization(TypedDict, closed=True):
    default_theme: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The default theme for this Quick Sight subscription.</p>"""
    default_email_customization_template: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The default email customization template.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AccountCustomization) -> dict:
    out: dict = {}
    if "default_theme" in value:
        out["DefaultTheme"] = value["default_theme"]
    if "default_email_customization_template" in value:
        out["DefaultEmailCustomizationTemplate"] = value[
            "default_email_customization_template"
        ]
    return out


def _deserialize_json(data: dict) -> AccountCustomization:
    out: AccountCustomization = {}  # type: ignore[typeddict-item]
    if data.get("DefaultTheme") is not None:
        out["default_theme"] = data["DefaultTheme"]
    if data.get("DefaultEmailCustomizationTemplate") is not None:
        out["default_email_customization_template"] = data[
            "DefaultEmailCustomizationTemplate"
        ]
    return out
