"""Generated from Smithy shape ``com.amazonaws.guardduty#ScanThreatName``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.file_paths
    import capo_guardduty.types.integer
    import capo_guardduty.types.string


class ScanThreatName(TypedDict, closed=True):
    name: NotRequired["capo_guardduty.types.string.String"]
    """<p>The name of the identified threat.</p>"""
    severity: NotRequired["capo_guardduty.types.string.String"]
    """<p>Severity of threat identified as part of the malware scan.</p>"""
    item_count: NotRequired["capo_guardduty.types.integer.Integer"]
    """<p>Total number of files infected with given threat.</p>"""
    file_paths: NotRequired["capo_guardduty.types.file_paths.FilePaths"]
    """<p>List of infected files in EBS volume with details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ScanThreatName:
    out: ScanThreatName = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("severity") is not None:
        out["severity"] = data["severity"]
    if data.get("itemCount") is not None:
        out["item_count"] = data["itemCount"]
    if data.get("filePaths") is not None:
        import capo_guardduty.types.file_paths

        out["file_paths"] = capo_guardduty.types.file_paths._deserialize_json(
            data["filePaths"]
        )
    return out
