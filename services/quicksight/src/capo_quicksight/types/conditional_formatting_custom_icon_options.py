"""Generated from Smithy shape ``com.amazonaws.quicksight#ConditionalFormattingCustomIconOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.icon
    import capo_quicksight.types.unicode_icon


class ConditionalFormattingCustomIconOptions(TypedDict, closed=True):
    icon: NotRequired["capo_quicksight.types.icon.Icon"]
    """<p>Determines the type of icon.</p>"""
    unicode_icon: NotRequired["capo_quicksight.types.unicode_icon.UnicodeIcon"]
    """<p>Determines the Unicode icon type.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ConditionalFormattingCustomIconOptions) -> dict:
    out: dict = {}
    if "icon" in value:
        import capo_quicksight.types.icon

        out["Icon"] = capo_quicksight.types.icon._serialize_json(value["icon"])
    if "unicode_icon" in value:
        out["UnicodeIcon"] = value["unicode_icon"]
    return out


def _deserialize_json(data: dict) -> ConditionalFormattingCustomIconOptions:
    out: ConditionalFormattingCustomIconOptions = {}  # type: ignore[typeddict-item]
    if data.get("Icon") is not None:
        import capo_quicksight.types.icon

        out["icon"] = capo_quicksight.types.icon._deserialize_json(data["Icon"])
    if data.get("UnicodeIcon") is not None:
        out["unicode_icon"] = data["UnicodeIcon"]
    return out
