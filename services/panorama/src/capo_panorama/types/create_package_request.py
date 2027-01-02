"""Generated from Smithy shape ``com.amazonaws.panorama#CreatePackageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.node_package_name
    import capo_panorama.types.tag_map


class CreatePackageRequest(TypedDict, closed=True):
    package_name: "capo_panorama.types.node_package_name.NodePackageName"
    """<p>A name for the package.</p>"""
    tags: NotRequired["capo_panorama.types.tag_map.TagMap"]
    """<p>Tags for the package.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreatePackageRequest) -> dict:
    out: dict = {}
    out["PackageName"] = value["package_name"]
    if "tags" in value:
        import capo_panorama.types.tag_map

        out["Tags"] = capo_panorama.types.tag_map._serialize_json(value["tags"])
    return out
