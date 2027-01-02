"""Generated from Smithy shape ``com.amazonaws.panorama#AlternateSoftwares``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_panorama.types.alternate_software_metadata

AlternateSoftwares: TypeAlias = list[
    "capo_panorama.types.alternate_software_metadata.AlternateSoftwareMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AlternateSoftwares:
    import capo_panorama.types.alternate_software_metadata

    out: AlternateSoftwares = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_panorama.types.alternate_software_metadata._deserialize_json(item)
        )
    return out
