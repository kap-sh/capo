"""Generated from Smithy shape ``com.amazonaws.backup#CalculatedLifecycle``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.timestamp


class CalculatedLifecycle(TypedDict, closed=True):
    move_to_cold_storage_at: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>A timestamp that specifies when to transition a recovery point to cold storage.</p>"""
    delete_at: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>A timestamp that specifies when to delete a recovery point.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CalculatedLifecycle:
    out: CalculatedLifecycle = {}  # type: ignore[typeddict-item]
    if data.get("MoveToColdStorageAt") is not None:
        import capo_backup.types.timestamp

        out["move_to_cold_storage_at"] = capo_backup.types.timestamp._deserialize_json(
            data["MoveToColdStorageAt"]
        )
    if data.get("DeleteAt") is not None:
        import capo_backup.types.timestamp

        out["delete_at"] = capo_backup.types.timestamp._deserialize_json(
            data["DeleteAt"]
        )
    return out
