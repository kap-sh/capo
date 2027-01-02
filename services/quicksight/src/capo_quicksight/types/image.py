"""Generated from Smithy shape ``com.amazonaws.quicksight#Image``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.image_source
    import capo_quicksight.types.string


class Image(TypedDict, closed=True):
    source: NotRequired["capo_quicksight.types.image_source.ImageSource"]
    """<p>The source of the logo image.</p>"""
    generated_image_url: NotRequired["capo_quicksight.types.string.String"]
    """<p>The URL that points to the generated logo image.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Image:
    out: Image = {}  # type: ignore[typeddict-item]
    if data.get("Source") is not None:
        import capo_quicksight.types.image_source

        out["source"] = capo_quicksight.types.image_source._deserialize_json(
            data["Source"]
        )
    if data.get("GeneratedImageUrl") is not None:
        out["generated_image_url"] = data["GeneratedImageUrl"]
    return out
