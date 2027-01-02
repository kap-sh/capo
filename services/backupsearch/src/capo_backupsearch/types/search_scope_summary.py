"""Generated from Smithy shape ``com.amazonaws.backupsearch#SearchScopeSummary``."""

from typing_extensions import NotRequired, TypedDict


class SearchScopeSummary(TypedDict, closed=True):
    total_recovery_points_to_scan_count: NotRequired["int"]
    """<p>This is the count of the total number of backups that will be scanned in a search.</p>"""
    total_items_to_scan_count: NotRequired["int"]
    """<p>This is the count of the total number of items that will be scanned in a search.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchScopeSummary:
    out: SearchScopeSummary = {}  # type: ignore[typeddict-item]
    if data.get("TotalRecoveryPointsToScanCount") is not None:
        out["total_recovery_points_to_scan_count"] = data[
            "TotalRecoveryPointsToScanCount"
        ]
    if data.get("TotalItemsToScanCount") is not None:
        out["total_items_to_scan_count"] = data["TotalItemsToScanCount"]
    return out
