"""Generated from Smithy shape ``com.amazonaws.quicksight#SimpleClusterMarker``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.hex_color


class SimpleClusterMarker(TypedDict, closed=True):
    color: NotRequired["capo_quicksight.types.hex_color.HexColor"]
    """<p>The color of the simple cluster marker.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SimpleClusterMarker) -> dict:
    out: dict = {}
    if "color" in value:
        out["Color"] = value["color"]
    return out


def _deserialize_json(data: dict) -> SimpleClusterMarker:
    out: SimpleClusterMarker = {}  # type: ignore[typeddict-item]
    if data.get("Color") is not None:
        out["color"] = data["Color"]
    return out
