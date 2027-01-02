"""Generated from Smithy shape ``com.amazonaws.quicksight#Spacing``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.length


class Spacing(TypedDict, closed=True):
    top: NotRequired["capo_quicksight.types.length.Length"]
    """<p>Define the top spacing.</p>"""
    bottom: NotRequired["capo_quicksight.types.length.Length"]
    """<p>Define the bottom spacing.</p>"""
    left: NotRequired["capo_quicksight.types.length.Length"]
    """<p>Define the left spacing.</p>"""
    right: NotRequired["capo_quicksight.types.length.Length"]
    """<p>Define the right spacing.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Spacing) -> dict:
    out: dict = {}
    if "top" in value:
        out["Top"] = value["top"]
    if "bottom" in value:
        out["Bottom"] = value["bottom"]
    if "left" in value:
        out["Left"] = value["left"]
    if "right" in value:
        out["Right"] = value["right"]
    return out


def _deserialize_json(data: dict) -> Spacing:
    out: Spacing = {}  # type: ignore[typeddict-item]
    if data.get("Top") is not None:
        out["top"] = data["Top"]
    if data.get("Bottom") is not None:
        out["bottom"] = data["Bottom"]
    if data.get("Left") is not None:
        out["left"] = data["Left"]
    if data.get("Right") is not None:
        out["right"] = data["Right"]
    return out
