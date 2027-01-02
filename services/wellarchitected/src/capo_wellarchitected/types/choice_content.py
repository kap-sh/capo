"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ChoiceContent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.choice_content_display_text
    import capo_wellarchitected.types.choice_content_url


class ChoiceContent(TypedDict, closed=True):
    display_text: NotRequired[
        "capo_wellarchitected.types.choice_content_display_text.ChoiceContentDisplayText"
    ]
    """<p>The display text for the choice content.</p>"""
    url: NotRequired["capo_wellarchitected.types.choice_content_url.ChoiceContentUrl"]
    """<p>The URL for the choice content.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ChoiceContent:
    out: ChoiceContent = {}  # type: ignore[typeddict-item]
    if data.get("DisplayText") is not None:
        out["display_text"] = data["DisplayText"]
    if data.get("Url") is not None:
        out["url"] = data["Url"]
    return out
