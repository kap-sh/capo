"""Generated from Smithy shape ``com.amazonaws.rekognition#DominantColor``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.percent
    import capo_rekognition.types.string
    import capo_rekognition.types.u_integer


class DominantColor(TypedDict, closed=True):
    red: NotRequired["capo_rekognition.types.u_integer.UInteger"]
    """<p>The Red RGB value for a dominant color.</p>"""
    blue: NotRequired["capo_rekognition.types.u_integer.UInteger"]
    """<p>The Blue RGB value for a dominant color.</p>"""
    green: NotRequired["capo_rekognition.types.u_integer.UInteger"]
    """<p>The Green RGB value for a dominant color.</p>"""
    hex_code: NotRequired["capo_rekognition.types.string.String"]
    """<p>The Hex code equivalent of the RGB values for a dominant color.</p>"""
    css_color: NotRequired["capo_rekognition.types.string.String"]
    """<p>The CSS color name of a dominant color.</p>"""
    simplified_color: NotRequired["capo_rekognition.types.string.String"]
    """<p>One of 12 simplified color names applied to a dominant color.</p>"""
    pixel_percent: NotRequired["capo_rekognition.types.percent.Percent"]
    """<p>The percentage of image pixels that have a given dominant color.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DominantColor:
    out: DominantColor = {}  # type: ignore[typeddict-item]
    if data.get("Red") is not None:
        out["red"] = data["Red"]
    if data.get("Blue") is not None:
        out["blue"] = data["Blue"]
    if data.get("Green") is not None:
        out["green"] = data["Green"]
    if data.get("HexCode") is not None:
        out["hex_code"] = data["HexCode"]
    if data.get("CSSColor") is not None:
        out["css_color"] = data["CSSColor"]
    if data.get("SimplifiedColor") is not None:
        out["simplified_color"] = data["SimplifiedColor"]
    if data.get("PixelPercent") is not None:
        out["pixel_percent"] = float(data["PixelPercent"])
    return out
