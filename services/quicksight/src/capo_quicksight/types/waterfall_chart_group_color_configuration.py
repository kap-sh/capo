"""Generated from Smithy shape ``com.amazonaws.quicksight#WaterfallChartGroupColorConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.hex_color


class WaterfallChartGroupColorConfiguration(TypedDict, closed=True):
    positive_bar_color: NotRequired["capo_quicksight.types.hex_color.HexColor"]
    """<p>Defines the color for the positive bars of a waterfall chart.</p>"""
    negative_bar_color: NotRequired["capo_quicksight.types.hex_color.HexColor"]
    """<p>Defines the color for the negative bars of a waterfall chart.</p>"""
    total_bar_color: NotRequired["capo_quicksight.types.hex_color.HexColor"]
    """<p>Defines the color for the total bars of a waterfall chart.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WaterfallChartGroupColorConfiguration) -> dict:
    out: dict = {}
    if "positive_bar_color" in value:
        out["PositiveBarColor"] = value["positive_bar_color"]
    if "negative_bar_color" in value:
        out["NegativeBarColor"] = value["negative_bar_color"]
    if "total_bar_color" in value:
        out["TotalBarColor"] = value["total_bar_color"]
    return out


def _deserialize_json(data: dict) -> WaterfallChartGroupColorConfiguration:
    out: WaterfallChartGroupColorConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("PositiveBarColor") is not None:
        out["positive_bar_color"] = data["PositiveBarColor"]
    if data.get("NegativeBarColor") is not None:
        out["negative_bar_color"] = data["NegativeBarColor"]
    if data.get("TotalBarColor") is not None:
        out["total_bar_color"] = data["TotalBarColor"]
    return out
