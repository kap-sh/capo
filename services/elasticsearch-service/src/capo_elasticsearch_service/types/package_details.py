"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#PackageDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.created_at
    import capo_elasticsearch_service.types.error_details
    import capo_elasticsearch_service.types.last_updated
    import capo_elasticsearch_service.types.package_description
    import capo_elasticsearch_service.types.package_id
    import capo_elasticsearch_service.types.package_name
    import capo_elasticsearch_service.types.package_status
    import capo_elasticsearch_service.types.package_type
    import capo_elasticsearch_service.types.package_version


class PackageDetails(TypedDict, closed=True):
    package_id: NotRequired["capo_elasticsearch_service.types.package_id.PackageID"]
    """<p>Internal ID of the package.</p>"""
    package_name: NotRequired[
        "capo_elasticsearch_service.types.package_name.PackageName"
    ]
    """<p>User specified name of the package.</p>"""
    package_type: NotRequired[
        "capo_elasticsearch_service.types.package_type.PackageType"
    ]
    """<p>Currently supports only TXT-DICTIONARY.</p>"""
    package_description: NotRequired[
        "capo_elasticsearch_service.types.package_description.PackageDescription"
    ]
    """<p>User-specified description of the package.</p>"""
    package_status: NotRequired[
        "capo_elasticsearch_service.types.package_status.PackageStatus"
    ]
    """<p>Current state of the package. Values are COPYING/COPY_FAILED/AVAILABLE/DELETING/DELETE_FAILED</p>"""
    created_at: NotRequired["capo_elasticsearch_service.types.created_at.CreatedAt"]
    """<p>Timestamp which tells creation date of the package.</p>"""
    last_updated_at: NotRequired[
        "capo_elasticsearch_service.types.last_updated.LastUpdated"
    ]
    available_package_version: NotRequired[
        "capo_elasticsearch_service.types.package_version.PackageVersion"
    ]
    error_details: NotRequired[
        "capo_elasticsearch_service.types.error_details.ErrorDetails"
    ]
    """<p>Additional information if the package is in an error state. Null otherwise.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PackageDetails:
    out: PackageDetails = {}  # type: ignore[typeddict-item]
    if data.get("PackageID") is not None:
        out["package_id"] = data["PackageID"]
    if data.get("PackageName") is not None:
        out["package_name"] = data["PackageName"]
    if data.get("PackageType") is not None:
        import capo_elasticsearch_service.types.package_type

        out["package_type"] = (
            capo_elasticsearch_service.types.package_type._deserialize_json(
                data["PackageType"]
            )
        )
    if data.get("PackageDescription") is not None:
        out["package_description"] = data["PackageDescription"]
    if data.get("PackageStatus") is not None:
        import capo_elasticsearch_service.types.package_status

        out["package_status"] = (
            capo_elasticsearch_service.types.package_status._deserialize_json(
                data["PackageStatus"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_elasticsearch_service.types.created_at

        out["created_at"] = (
            capo_elasticsearch_service.types.created_at._deserialize_json(
                data["CreatedAt"]
            )
        )
    if data.get("LastUpdatedAt") is not None:
        import capo_elasticsearch_service.types.last_updated

        out["last_updated_at"] = (
            capo_elasticsearch_service.types.last_updated._deserialize_json(
                data["LastUpdatedAt"]
            )
        )
    if data.get("AvailablePackageVersion") is not None:
        out["available_package_version"] = data["AvailablePackageVersion"]
    if data.get("ErrorDetails") is not None:
        import capo_elasticsearch_service.types.error_details

        out["error_details"] = (
            capo_elasticsearch_service.types.error_details._deserialize_json(
                data["ErrorDetails"]
            )
        )
    return out
