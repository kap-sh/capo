"""Generated from Smithy shape ``com.amazonaws.wickr#ConsentPopupConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.generic_string


class ConsentPopupConfig(TypedDict, closed=True):
    enabled: "bool"
    """<p>Whether the consent popup is enabled. When set to true, the popup is displayed to users on login.</p>"""
    header: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>Header text displayed at the top of the consent popup. Maximum 100 characters.</p>"""
    content: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>Body content of the consent popup in Markdown format. Maximum 5000 characters.</p>"""
    close_button_label: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>Label for the close button on the consent popup. Maximum 20 characters. Defaults to "Acknowledge" if not provided.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ConsentPopupConfig) -> dict:
    out: dict = {}
    out["enabled"] = value["enabled"]
    if "header" in value:
        out["header"] = value["header"]
    if "content" in value:
        out["content"] = value["content"]
    if "close_button_label" in value:
        out["closeButtonLabel"] = value["close_button_label"]
    return out
