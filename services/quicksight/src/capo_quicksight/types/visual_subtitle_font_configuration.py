"""Generated from Smithy shape ``com.amazonaws.quicksight#VisualSubtitleFontConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.font_configuration
    import capo_quicksight.types.horizontal_text_alignment
    import capo_quicksight.types.text_transform


class VisualSubtitleFontConfiguration(TypedDict, closed=True):
    font_configuration: NotRequired[
        "capo_quicksight.types.font_configuration.FontConfiguration"
    ]
    text_alignment: NotRequired[
        "capo_quicksight.types.horizontal_text_alignment.HorizontalTextAlignment"
    ]
    """<p>Determines the alignment of visual sub-title.</p>"""
    text_transform: NotRequired["capo_quicksight.types.text_transform.TextTransform"]
    """<p>Determines the text transformation of visual sub-title.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VisualSubtitleFontConfiguration) -> dict:
    out: dict = {}
    if "font_configuration" in value:
        import capo_quicksight.types.font_configuration

        out["FontConfiguration"] = (
            capo_quicksight.types.font_configuration._serialize_json(
                value["font_configuration"]
            )
        )
    if "text_alignment" in value:
        import capo_quicksight.types.horizontal_text_alignment

        out["TextAlignment"] = (
            capo_quicksight.types.horizontal_text_alignment._serialize_json(
                value["text_alignment"]
            )
        )
    if "text_transform" in value:
        import capo_quicksight.types.text_transform

        out["TextTransform"] = capo_quicksight.types.text_transform._serialize_json(
            value["text_transform"]
        )
    return out


def _deserialize_json(data: dict) -> VisualSubtitleFontConfiguration:
    out: VisualSubtitleFontConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("FontConfiguration") is not None:
        import capo_quicksight.types.font_configuration

        out["font_configuration"] = (
            capo_quicksight.types.font_configuration._deserialize_json(
                data["FontConfiguration"]
            )
        )
    if data.get("TextAlignment") is not None:
        import capo_quicksight.types.horizontal_text_alignment

        out["text_alignment"] = (
            capo_quicksight.types.horizontal_text_alignment._deserialize_json(
                data["TextAlignment"]
            )
        )
    if data.get("TextTransform") is not None:
        import capo_quicksight.types.text_transform

        out["text_transform"] = capo_quicksight.types.text_transform._deserialize_json(
            data["TextTransform"]
        )
    return out
