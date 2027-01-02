"""Generated from Smithy shape ``com.amazonaws.quicksight#FreeFormLayoutCanvasSizeOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.free_form_layout_screen_canvas_size_options


class FreeFormLayoutCanvasSizeOptions(TypedDict, closed=True):
    screen_canvas_size_options: NotRequired[
        "capo_quicksight.types.free_form_layout_screen_canvas_size_options.FreeFormLayoutScreenCanvasSizeOptions"
    ]
    """<p>The options that determine the sizing of the canvas used in a free-form layout.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FreeFormLayoutCanvasSizeOptions) -> dict:
    out: dict = {}
    if "screen_canvas_size_options" in value:
        import capo_quicksight.types.free_form_layout_screen_canvas_size_options

        out["ScreenCanvasSizeOptions"] = (
            capo_quicksight.types.free_form_layout_screen_canvas_size_options._serialize_json(
                value["screen_canvas_size_options"]
            )
        )
    return out


def _deserialize_json(data: dict) -> FreeFormLayoutCanvasSizeOptions:
    out: FreeFormLayoutCanvasSizeOptions = {}  # type: ignore[typeddict-item]
    if data.get("ScreenCanvasSizeOptions") is not None:
        import capo_quicksight.types.free_form_layout_screen_canvas_size_options

        out["screen_canvas_size_options"] = (
            capo_quicksight.types.free_form_layout_screen_canvas_size_options._deserialize_json(
                data["ScreenCanvasSizeOptions"]
            )
        )
    return out
