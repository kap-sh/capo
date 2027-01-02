"""Generated from Smithy shape ``com.amazonaws.quicksight#ImageSet``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_quicksight.errors import DeserializationError

if TYPE_CHECKING:
    import capo_quicksight.types.image


class ImageSet(TypedDict, closed=True):
    original: "capo_quicksight.types.image.Image"
    """<p>The original image.</p>"""
    height64: NotRequired["capo_quicksight.types.image.Image"]
    """<p>The image with the height set to 64 pixels.</p>"""
    height32: NotRequired["capo_quicksight.types.image.Image"]
    """<p>The image with the height set to 32 pixels.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ImageSet:
    out: ImageSet = {}  # type: ignore[typeddict-item]
    if data.get("Original") is not None:
        import capo_quicksight.types.image

        out["original"] = capo_quicksight.types.image._deserialize_json(
            data["Original"]
        )
    else:
        raise DeserializationError("ImageSet.original required")
    if data.get("Height64") is not None:
        import capo_quicksight.types.image

        out["height64"] = capo_quicksight.types.image._deserialize_json(
            data["Height64"]
        )
    if data.get("Height32") is not None:
        import capo_quicksight.types.image

        out["height32"] = capo_quicksight.types.image._deserialize_json(
            data["Height32"]
        )
    return out
