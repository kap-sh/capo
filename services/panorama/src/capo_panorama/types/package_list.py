"""Generated from Smithy shape ``com.amazonaws.panorama#PackageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_panorama.types.package_list_item

PackageList: TypeAlias = list["capo_panorama.types.package_list_item.PackageListItem"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PackageList:
    import capo_panorama.types.package_list_item

    out: PackageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_panorama.types.package_list_item._deserialize_json(item))
    return out
