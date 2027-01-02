"""Generated from Smithy shape ``com.amazonaws.panorama#CreatePackageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_panorama.errors import DeserializationError

if TYPE_CHECKING:
    import capo_panorama.types.node_package_arn
    import capo_panorama.types.node_package_id
    import capo_panorama.types.storage_location


class CreatePackageResponse(TypedDict, closed=True):
    package_id: NotRequired["capo_panorama.types.node_package_id.NodePackageId"]
    """<p>The package's ID.</p>"""
    arn: NotRequired["capo_panorama.types.node_package_arn.NodePackageArn"]
    """<p>The package's ARN.</p>"""
    storage_location: "capo_panorama.types.storage_location.StorageLocation"
    """<p>The package's storage location.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreatePackageResponse:
    out: CreatePackageResponse = {}  # type: ignore[typeddict-item]
    if data.get("PackageId") is not None:
        out["package_id"] = data["PackageId"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("StorageLocation") is not None:
        import capo_panorama.types.storage_location

        out["storage_location"] = (
            capo_panorama.types.storage_location._deserialize_json(
                data["StorageLocation"]
            )
        )
    else:
        raise DeserializationError("CreatePackageResponse.storage_location required")
    return out
