"""Generated from Smithy shape ``com.amazonaws.licensemanager#CrossAccountDiscoveryServiceStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.string


class CrossAccountDiscoveryServiceStatus(TypedDict, closed=True):
    message: NotRequired["capo_license_manager.types.string.String"]
    """<p>Status message for cross-account discovery service.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CrossAccountDiscoveryServiceStatus:
    out: CrossAccountDiscoveryServiceStatus = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
