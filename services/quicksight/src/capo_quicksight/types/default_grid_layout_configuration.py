"""Generated from Smithy shape ``com.amazonaws.quicksight#DefaultGridLayoutConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_quicksight.errors import DeserializationError

if TYPE_CHECKING:
    import capo_quicksight.types.grid_layout_canvas_size_options


class DefaultGridLayoutConfiguration(TypedDict, closed=True):
    canvas_size_options: "capo_quicksight.types.grid_layout_canvas_size_options.GridLayoutCanvasSizeOptions"
    """<p>Determines the screen canvas size options for a grid layout.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DefaultGridLayoutConfiguration) -> dict:
    out: dict = {}
    import capo_quicksight.types.grid_layout_canvas_size_options

    out["CanvasSizeOptions"] = (
        capo_quicksight.types.grid_layout_canvas_size_options._serialize_json(
            value["canvas_size_options"]
        )
    )
    return out


def _deserialize_json(data: dict) -> DefaultGridLayoutConfiguration:
    out: DefaultGridLayoutConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("CanvasSizeOptions") is not None:
        import capo_quicksight.types.grid_layout_canvas_size_options

        out["canvas_size_options"] = (
            capo_quicksight.types.grid_layout_canvas_size_options._deserialize_json(
                data["CanvasSizeOptions"]
            )
        )
    else:
        raise DeserializationError(
            "DefaultGridLayoutConfiguration.canvas_size_options required"
        )
    return out
