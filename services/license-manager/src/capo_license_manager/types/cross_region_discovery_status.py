"""Generated from Smithy shape ``com.amazonaws.licensemanager#CrossRegionDiscoveryStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.region_status_map


class CrossRegionDiscoveryStatus(TypedDict, closed=True):
    message: NotRequired["capo_license_manager.types.region_status_map.RegionStatusMap"]
    """<p>Map of region status messages for cross-region discovery.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CrossRegionDiscoveryStatus:
    out: CrossRegionDiscoveryStatus = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        import capo_license_manager.types.region_status_map

        out["message"] = (
            capo_license_manager.types.region_status_map._deserialize_aws_json_1_1(
                data["Message"]
            )
        )
    return out
