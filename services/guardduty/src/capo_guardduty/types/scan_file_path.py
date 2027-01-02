"""Generated from Smithy shape ``com.amazonaws.guardduty#ScanFilePath``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string


class ScanFilePath(TypedDict, closed=True):
    file_path: NotRequired["capo_guardduty.types.string.String"]
    """<p>The file path of the infected file.</p>"""
    volume_arn: NotRequired["capo_guardduty.types.string.String"]
    """<p>EBS volume ARN details of the infected file.</p>"""
    hash: NotRequired["capo_guardduty.types.string.String"]
    """<p>The hash value of the infected file.</p>"""
    file_name: NotRequired["capo_guardduty.types.string.String"]
    """<p>File name of the infected file.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ScanFilePath:
    out: ScanFilePath = {}  # type: ignore[typeddict-item]
    if data.get("filePath") is not None:
        out["file_path"] = data["filePath"]
    if data.get("volumeArn") is not None:
        out["volume_arn"] = data["volumeArn"]
    if data.get("hash") is not None:
        out["hash"] = data["hash"]
    if data.get("fileName") is not None:
        out["file_name"] = data["fileName"]
    return out
