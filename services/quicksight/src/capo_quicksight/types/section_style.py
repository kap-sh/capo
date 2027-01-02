"""Generated from Smithy shape ``com.amazonaws.quicksight#SectionStyle``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.pixel_length
    import capo_quicksight.types.spacing


class SectionStyle(TypedDict, closed=True):
    height: NotRequired["capo_quicksight.types.pixel_length.PixelLength"]
    """<p>The height of a section.</p> <p>Heights can only be defined for header and footer sections. The default height margin is 0.5 inches. </p>"""
    padding: NotRequired["capo_quicksight.types.spacing.Spacing"]
    """<p>The spacing between section content and its top, bottom, left, and right edges.</p> <p>There is no padding by default.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SectionStyle) -> dict:
    out: dict = {}
    if "height" in value:
        out["Height"] = value["height"]
    if "padding" in value:
        import capo_quicksight.types.spacing

        out["Padding"] = capo_quicksight.types.spacing._serialize_json(value["padding"])
    return out


def _deserialize_json(data: dict) -> SectionStyle:
    out: SectionStyle = {}  # type: ignore[typeddict-item]
    if data.get("Height") is not None:
        out["height"] = data["Height"]
    if data.get("Padding") is not None:
        import capo_quicksight.types.spacing

        out["padding"] = capo_quicksight.types.spacing._deserialize_json(
            data["Padding"]
        )
    return out
