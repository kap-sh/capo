"""Generated from Smithy shape ``com.amazonaws.iotsitewise#Image``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.id
    import capo_iotsitewise.types.image_file


class Image(TypedDict, closed=True):
    id: NotRequired["capo_iotsitewise.types.id.ID"]
    """<p>The ID of an existing image. Specify this parameter to keep an existing image.</p>"""
    file: NotRequired["capo_iotsitewise.types.image_file.ImageFile"]


# --- restJson1 ser/de ---
def _serialize_json(value: Image) -> dict:
    out: dict = {}
    if "id" in value:
        out["id"] = value["id"]
    if "file" in value:
        import capo_iotsitewise.types.image_file

        out["file"] = capo_iotsitewise.types.image_file._serialize_json(value["file"])
    return out
