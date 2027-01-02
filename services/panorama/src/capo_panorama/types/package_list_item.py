"""Generated from Smithy shape ``com.amazonaws.panorama#PackageListItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.node_package_arn
    import capo_panorama.types.node_package_id
    import capo_panorama.types.node_package_name
    import capo_panorama.types.tag_map
    import capo_panorama.types.time_stamp


class PackageListItem(TypedDict, closed=True):
    package_id: NotRequired["capo_panorama.types.node_package_id.NodePackageId"]
    """<p>The package's ID.</p>"""
    package_name: NotRequired["capo_panorama.types.node_package_name.NodePackageName"]
    """<p>The package's name.</p>"""
    arn: NotRequired["capo_panorama.types.node_package_arn.NodePackageArn"]
    """<p>The package's ARN.</p>"""
    created_time: NotRequired["capo_panorama.types.time_stamp.TimeStamp"]
    """<p>When the package was created.</p>"""
    tags: NotRequired["capo_panorama.types.tag_map.TagMap"]
    """<p>The package's tags.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PackageListItem:
    out: PackageListItem = {}  # type: ignore[typeddict-item]
    if data.get("PackageId") is not None:
        out["package_id"] = data["PackageId"]
    if data.get("PackageName") is not None:
        out["package_name"] = data["PackageName"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("CreatedTime") is not None:
        import capo_panorama.types.time_stamp

        out["created_time"] = capo_panorama.types.time_stamp._deserialize_json(
            data["CreatedTime"]
        )
    if data.get("Tags") is not None:
        import capo_panorama.types.tag_map

        out["tags"] = capo_panorama.types.tag_map._deserialize_json(data["Tags"])
    return out
