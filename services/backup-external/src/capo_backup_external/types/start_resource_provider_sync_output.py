"""Generated from Smithy shape ``com.amazonaws.backupexternal#StartResourceProviderSyncOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime


class StartResourceProviderSyncOutput(TypedDict, closed=True):
    sync_started_at: NotRequired["datetime.datetime"]
    """The date and time that synchronization of the resource provider's resource targets started."""


# --- restJson1 ser/de ---
def serialize_json(value: StartResourceProviderSyncOutput) -> dict:
    out: dict = {}
    if "sync_started_at" in value:
        import capo_backup_external.types._prelude.timestamp

        out["SyncStartedAt"] = (
            capo_backup_external.types._prelude.timestamp.serialize_json(
                value["sync_started_at"]
            )
        )
    return out


def deserialize_json(data: dict) -> StartResourceProviderSyncOutput:
    out: StartResourceProviderSyncOutput = {}  # type: ignore[typeddict-item]
    if data.get("SyncStartedAt") is not None:
        import capo_backup_external.types._prelude.timestamp

        out["sync_started_at"] = (
            capo_backup_external.types._prelude.timestamp.deserialize_json(
                data["SyncStartedAt"]
            )
        )
    return out
