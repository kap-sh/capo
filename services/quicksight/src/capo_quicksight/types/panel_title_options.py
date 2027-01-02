"""Generated from Smithy shape ``com.amazonaws.quicksight#PanelTitleOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.font_configuration
    import capo_quicksight.types.horizontal_text_alignment
    import capo_quicksight.types.visibility


class PanelTitleOptions(TypedDict, closed=True):
    visibility: NotRequired["capo_quicksight.types.visibility.Visibility"]
    """<p>Determines whether or not panel titles are displayed.</p>"""
    font_configuration: NotRequired[
        "capo_quicksight.types.font_configuration.FontConfiguration"
    ]
    horizontal_text_alignment: NotRequired[
        "capo_quicksight.types.horizontal_text_alignment.HorizontalTextAlignment"
    ]
    """<p>Sets the horizontal text alignment of the title within each panel.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PanelTitleOptions) -> dict:
    out: dict = {}
    if "visibility" in value:
        import capo_quicksight.types.visibility

        out["Visibility"] = capo_quicksight.types.visibility._serialize_json(
            value["visibility"]
        )
    if "font_configuration" in value:
        import capo_quicksight.types.font_configuration

        out["FontConfiguration"] = (
            capo_quicksight.types.font_configuration._serialize_json(
                value["font_configuration"]
            )
        )
    if "horizontal_text_alignment" in value:
        import capo_quicksight.types.horizontal_text_alignment

        out["HorizontalTextAlignment"] = (
            capo_quicksight.types.horizontal_text_alignment._serialize_json(
                value["horizontal_text_alignment"]
            )
        )
    return out


def _deserialize_json(data: dict) -> PanelTitleOptions:
    out: PanelTitleOptions = {}  # type: ignore[typeddict-item]
    if data.get("Visibility") is not None:
        import capo_quicksight.types.visibility

        out["visibility"] = capo_quicksight.types.visibility._deserialize_json(
            data["Visibility"]
        )
    if data.get("FontConfiguration") is not None:
        import capo_quicksight.types.font_configuration

        out["font_configuration"] = (
            capo_quicksight.types.font_configuration._deserialize_json(
                data["FontConfiguration"]
            )
        )
    if data.get("HorizontalTextAlignment") is not None:
        import capo_quicksight.types.horizontal_text_alignment

        out["horizontal_text_alignment"] = (
            capo_quicksight.types.horizontal_text_alignment._deserialize_json(
                data["HorizontalTextAlignment"]
            )
        )
    return out
