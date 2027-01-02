"""Generated from Smithy shape ``com.amazonaws.quicksight#BoxPlotStyleOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.box_plot_fill_style


class BoxPlotStyleOptions(TypedDict, closed=True):
    fill_style: NotRequired[
        "capo_quicksight.types.box_plot_fill_style.BoxPlotFillStyle"
    ]
    """<p>The fill styles (solid, transparent) of the box plot.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BoxPlotStyleOptions) -> dict:
    out: dict = {}
    if "fill_style" in value:
        import capo_quicksight.types.box_plot_fill_style

        out["FillStyle"] = capo_quicksight.types.box_plot_fill_style._serialize_json(
            value["fill_style"]
        )
    return out


def _deserialize_json(data: dict) -> BoxPlotStyleOptions:
    out: BoxPlotStyleOptions = {}  # type: ignore[typeddict-item]
    if data.get("FillStyle") is not None:
        import capo_quicksight.types.box_plot_fill_style

        out["fill_style"] = capo_quicksight.types.box_plot_fill_style._deserialize_json(
            data["FillStyle"]
        )
    return out
