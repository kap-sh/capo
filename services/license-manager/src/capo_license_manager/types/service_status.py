"""Generated from Smithy shape ``com.amazonaws.licensemanager#ServiceStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.cross_account_discovery_service_status
    import capo_license_manager.types.cross_region_discovery_status


class ServiceStatus(TypedDict, closed=True):
    cross_account_discovery: NotRequired[
        "capo_license_manager.types.cross_account_discovery_service_status.CrossAccountDiscoveryServiceStatus"
    ]
    """<p>Status of cross-account discovery service.</p>"""
    cross_region_discovery: NotRequired[
        "capo_license_manager.types.cross_region_discovery_status.CrossRegionDiscoveryStatus"
    ]
    """<p>Status of cross-region discovery service.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ServiceStatus:
    out: ServiceStatus = {}  # type: ignore[typeddict-item]
    if data.get("CrossAccountDiscovery") is not None:
        import capo_license_manager.types.cross_account_discovery_service_status

        out["cross_account_discovery"] = (
            capo_license_manager.types.cross_account_discovery_service_status._deserialize_aws_json_1_1(
                data["CrossAccountDiscovery"]
            )
        )
    if data.get("CrossRegionDiscovery") is not None:
        import capo_license_manager.types.cross_region_discovery_status

        out["cross_region_discovery"] = (
            capo_license_manager.types.cross_region_discovery_status._deserialize_aws_json_1_1(
                data["CrossRegionDiscovery"]
            )
        )
    return out
