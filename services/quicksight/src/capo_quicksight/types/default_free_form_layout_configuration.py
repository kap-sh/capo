"""Generated from Smithy shape ``com.amazonaws.quicksight#DefaultFreeFormLayoutConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_quicksight.errors import DeserializationError

if TYPE_CHECKING:
    import capo_quicksight.types.free_form_layout_canvas_size_options


class DefaultFreeFormLayoutConfiguration(TypedDict, closed=True):
    canvas_size_options: "capo_quicksight.types.free_form_layout_canvas_size_options.FreeFormLayoutCanvasSizeOptions"
    """<p>Determines the screen canvas size options for a free-form layout.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DefaultFreeFormLayoutConfiguration) -> dict:
    out: dict = {}
    import capo_quicksight.types.free_form_layout_canvas_size_options

    out["CanvasSizeOptions"] = (
        capo_quicksight.types.free_form_layout_canvas_size_options._serialize_json(
            value["canvas_size_options"]
        )
    )
    return out


def _deserialize_json(data: dict) -> DefaultFreeFormLayoutConfiguration:
    out: DefaultFreeFormLayoutConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("CanvasSizeOptions") is not None:
        import capo_quicksight.types.free_form_layout_canvas_size_options

        out["canvas_size_options"] = (
            capo_quicksight.types.free_form_layout_canvas_size_options._deserialize_json(
                data["CanvasSizeOptions"]
            )
        )
    else:
        raise DeserializationError(
            "DefaultFreeFormLayoutConfiguration.canvas_size_options required"
        )
    return out
