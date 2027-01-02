"""Generated from Smithy shape ``com.amazonaws.quicksight#FontConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.font_decoration
    import capo_quicksight.types.font_size
    import capo_quicksight.types.font_style
    import capo_quicksight.types.font_weight
    import capo_quicksight.types.hex_color
    import capo_quicksight.types.limited_string


class FontConfiguration(TypedDict, closed=True):
    font_size: NotRequired["capo_quicksight.types.font_size.FontSize"]
    """<p>The option that determines the text display size.</p>"""
    font_decoration: NotRequired["capo_quicksight.types.font_decoration.FontDecoration"]
    """<p>Determines the appearance of decorative lines on the text.</p>"""
    font_color: NotRequired["capo_quicksight.types.hex_color.HexColor"]
    """<p>Determines the color of the text.</p>"""
    font_weight: NotRequired["capo_quicksight.types.font_weight.FontWeight"]
    """<p>The option that determines the text display weight, or boldness.</p>"""
    font_style: NotRequired["capo_quicksight.types.font_style.FontStyle"]
    """<p>Determines the text display face that is inherited by the given font family.</p>"""
    font_family: NotRequired["capo_quicksight.types.limited_string.LimitedString"]
    """<p>The font family that you want to use.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FontConfiguration) -> dict:
    out: dict = {}
    if "font_size" in value:
        import capo_quicksight.types.font_size

        out["FontSize"] = capo_quicksight.types.font_size._serialize_json(
            value["font_size"]
        )
    if "font_decoration" in value:
        import capo_quicksight.types.font_decoration

        out["FontDecoration"] = capo_quicksight.types.font_decoration._serialize_json(
            value["font_decoration"]
        )
    if "font_color" in value:
        out["FontColor"] = value["font_color"]
    if "font_weight" in value:
        import capo_quicksight.types.font_weight

        out["FontWeight"] = capo_quicksight.types.font_weight._serialize_json(
            value["font_weight"]
        )
    if "font_style" in value:
        import capo_quicksight.types.font_style

        out["FontStyle"] = capo_quicksight.types.font_style._serialize_json(
            value["font_style"]
        )
    if "font_family" in value:
        out["FontFamily"] = value["font_family"]
    return out


def _deserialize_json(data: dict) -> FontConfiguration:
    out: FontConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("FontSize") is not None:
        import capo_quicksight.types.font_size

        out["font_size"] = capo_quicksight.types.font_size._deserialize_json(
            data["FontSize"]
        )
    if data.get("FontDecoration") is not None:
        import capo_quicksight.types.font_decoration

        out["font_decoration"] = (
            capo_quicksight.types.font_decoration._deserialize_json(
                data["FontDecoration"]
            )
        )
    if data.get("FontColor") is not None:
        out["font_color"] = data["FontColor"]
    if data.get("FontWeight") is not None:
        import capo_quicksight.types.font_weight

        out["font_weight"] = capo_quicksight.types.font_weight._deserialize_json(
            data["FontWeight"]
        )
    if data.get("FontStyle") is not None:
        import capo_quicksight.types.font_style

        out["font_style"] = capo_quicksight.types.font_style._deserialize_json(
            data["FontStyle"]
        )
    if data.get("FontFamily") is not None:
        out["font_family"] = data["FontFamily"]
    return out
