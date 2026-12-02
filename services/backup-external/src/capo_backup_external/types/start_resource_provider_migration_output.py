"""Generated from Smithy shape ``com.amazonaws.backupexternal#StartResourceProviderMigrationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime


class StartResourceProviderMigrationOutput(TypedDict, closed=True):
    migration_started_at: NotRequired["datetime.datetime"]
    """The date and time that migration of the resource provider started."""


# --- restJson1 ser/de ---
def serialize_json(value: StartResourceProviderMigrationOutput) -> dict:
    out: dict = {}
    if "migration_started_at" in value:
        import capo_backup_external.types._prelude.timestamp

        out["MigrationStartedAt"] = (
            capo_backup_external.types._prelude.timestamp.serialize_json(
                value["migration_started_at"]
            )
        )
    return out


def deserialize_json(data: dict) -> StartResourceProviderMigrationOutput:
    out: StartResourceProviderMigrationOutput = {}  # type: ignore[typeddict-item]
    if data.get("MigrationStartedAt") is not None:
        import capo_backup_external.types._prelude.timestamp

        out["migration_started_at"] = (
            capo_backup_external.types._prelude.timestamp.deserialize_json(
                data["MigrationStartedAt"]
            )
        )
    return out
