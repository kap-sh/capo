"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEcrRepositoryImageScanningConfigurationDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.boolean


class AwsEcrRepositoryImageScanningConfigurationDetails(TypedDict, closed=True):
    scan_on_push: NotRequired["capo_securityhub.types.boolean.Boolean"]
    """<p>Whether to scan images after they are pushed to a repository.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEcrRepositoryImageScanningConfigurationDetails) -> dict:
    out: dict = {}
    if "scan_on_push" in value:
        out["ScanOnPush"] = value["scan_on_push"]
    return out


def _deserialize_json(data: dict) -> AwsEcrRepositoryImageScanningConfigurationDetails:
    out: AwsEcrRepositoryImageScanningConfigurationDetails = {}  # type: ignore[typeddict-item]
    if data.get("ScanOnPush") is not None:
        out["scan_on_push"] = data["ScanOnPush"]
    return out
