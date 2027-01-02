"""Generated from Smithy shape ``com.amazonaws.panorama#PackageObjects``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_panorama.types.package_object

PackageObjects: TypeAlias = list["capo_panorama.types.package_object.PackageObject"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PackageObjects:
    import capo_panorama.types.package_object

    out: PackageObjects = []
    for item in data:
        if item is None:
            continue
        out.append(capo_panorama.types.package_object._deserialize_json(item))
    return out
