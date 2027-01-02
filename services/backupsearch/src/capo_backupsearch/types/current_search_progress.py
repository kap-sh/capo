"""Generated from Smithy shape ``com.amazonaws.backupsearch#CurrentSearchProgress``."""

from typing_extensions import NotRequired, TypedDict


class CurrentSearchProgress(TypedDict, closed=True):
    recovery_points_scanned_count: NotRequired["int"]
    """<p>This number is the sum of all backups that have been scanned so far during a search job.</p>"""
    items_scanned_count: NotRequired["int"]
    """<p>This number is the sum of all items that have been scanned so far during a search job.</p>"""
    items_matched_count: NotRequired["int"]
    """<p>This number is the sum of all items that match the item filters in a search job in progress.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CurrentSearchProgress:
    out: CurrentSearchProgress = {}  # type: ignore[typeddict-item]
    if data.get("RecoveryPointsScannedCount") is not None:
        out["recovery_points_scanned_count"] = data["RecoveryPointsScannedCount"]
    if data.get("ItemsScannedCount") is not None:
        out["items_scanned_count"] = data["ItemsScannedCount"]
    if data.get("ItemsMatchedCount") is not None:
        out["items_matched_count"] = data["ItemsMatchedCount"]
    return out
