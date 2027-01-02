"""Generated from Smithy shape ``com.amazonaws.quicksight#DefaultSectionBasedLayoutConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_quicksight.errors import DeserializationError

if TYPE_CHECKING:
    import capo_quicksight.types.section_based_layout_canvas_size_options


class DefaultSectionBasedLayoutConfiguration(TypedDict, closed=True):
    canvas_size_options: "capo_quicksight.types.section_based_layout_canvas_size_options.SectionBasedLayoutCanvasSizeOptions"
    """<p>Determines the screen canvas size options for a section-based layout.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DefaultSectionBasedLayoutConfiguration) -> dict:
    out: dict = {}
    import capo_quicksight.types.section_based_layout_canvas_size_options

    out["CanvasSizeOptions"] = (
        capo_quicksight.types.section_based_layout_canvas_size_options._serialize_json(
            value["canvas_size_options"]
        )
    )
    return out


def _deserialize_json(data: dict) -> DefaultSectionBasedLayoutConfiguration:
    out: DefaultSectionBasedLayoutConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("CanvasSizeOptions") is not None:
        import capo_quicksight.types.section_based_layout_canvas_size_options

        out["canvas_size_options"] = (
            capo_quicksight.types.section_based_layout_canvas_size_options._deserialize_json(
                data["CanvasSizeOptions"]
            )
        )
    else:
        raise DeserializationError(
            "DefaultSectionBasedLayoutConfiguration.canvas_size_options required"
        )
    return out
