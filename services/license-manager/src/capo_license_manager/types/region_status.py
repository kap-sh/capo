"""Generated from Smithy shape ``com.amazonaws.licensemanager#RegionStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.string


class RegionStatus(TypedDict, closed=True):
    status: NotRequired["capo_license_manager.types.string.String"]
    """<p>Status value for the region.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RegionStatus:
    out: RegionStatus = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    return out
