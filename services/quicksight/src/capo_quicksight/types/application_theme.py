"""Generated from Smithy shape ``com.amazonaws.quicksight#ApplicationTheme``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.brand_color_palette
    import capo_quicksight.types.brand_element_style
    import capo_quicksight.types.contextual_accent_palette


class ApplicationTheme(TypedDict, closed=True):
    brand_color_palette: NotRequired[
        "capo_quicksight.types.brand_color_palette.BrandColorPalette"
    ]
    """<p>The color palette.</p>"""
    contextual_accent_palette: NotRequired[
        "capo_quicksight.types.contextual_accent_palette.ContextualAccentPalette"
    ]
    """<p>The contextual accent palette.</p>"""
    brand_element_style: NotRequired[
        "capo_quicksight.types.brand_element_style.BrandElementStyle"
    ]
    """<p>The element style.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ApplicationTheme) -> dict:
    out: dict = {}
    if "brand_color_palette" in value:
        import capo_quicksight.types.brand_color_palette

        out["BrandColorPalette"] = (
            capo_quicksight.types.brand_color_palette._serialize_json(
                value["brand_color_palette"]
            )
        )
    if "contextual_accent_palette" in value:
        import capo_quicksight.types.contextual_accent_palette

        out["ContextualAccentPalette"] = (
            capo_quicksight.types.contextual_accent_palette._serialize_json(
                value["contextual_accent_palette"]
            )
        )
    if "brand_element_style" in value:
        import capo_quicksight.types.brand_element_style

        out["BrandElementStyle"] = (
            capo_quicksight.types.brand_element_style._serialize_json(
                value["brand_element_style"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ApplicationTheme:
    out: ApplicationTheme = {}  # type: ignore[typeddict-item]
    if data.get("BrandColorPalette") is not None:
        import capo_quicksight.types.brand_color_palette

        out["brand_color_palette"] = (
            capo_quicksight.types.brand_color_palette._deserialize_json(
                data["BrandColorPalette"]
            )
        )
    if data.get("ContextualAccentPalette") is not None:
        import capo_quicksight.types.contextual_accent_palette

        out["contextual_accent_palette"] = (
            capo_quicksight.types.contextual_accent_palette._deserialize_json(
                data["ContextualAccentPalette"]
            )
        )
    if data.get("BrandElementStyle") is not None:
        import capo_quicksight.types.brand_element_style

        out["brand_element_style"] = (
            capo_quicksight.types.brand_element_style._deserialize_json(
                data["BrandElementStyle"]
            )
        )
    return out
