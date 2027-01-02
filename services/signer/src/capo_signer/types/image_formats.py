"""Generated from Smithy shape ``com.amazonaws.signer#ImageFormats``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_signer.types.image_format

ImageFormats: TypeAlias = list["capo_signer.types.image_format.ImageFormat"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ImageFormats:
    import capo_signer.types.image_format

    out: ImageFormats = []
    for item in data:
        if item is None:
            continue
        out.append(capo_signer.types.image_format._deserialize_json(item))
    return out
