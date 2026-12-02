"""Generated from Smithy shape ``com.amazonaws.backupexternal#StartResourceProviderAgentUpgradeOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime


class StartResourceProviderAgentUpgradeOutput(TypedDict, closed=True):
    upgrade_started_at: NotRequired["datetime.datetime"]
    """The date and time that the resource provider's agent upgrade started."""


# --- restJson1 ser/de ---
def serialize_json(value: StartResourceProviderAgentUpgradeOutput) -> dict:
    out: dict = {}
    if "upgrade_started_at" in value:
        import capo_backup_external.types._prelude.timestamp

        out["UpgradeStartedAt"] = (
            capo_backup_external.types._prelude.timestamp.serialize_json(
                value["upgrade_started_at"]
            )
        )
    return out


def deserialize_json(data: dict) -> StartResourceProviderAgentUpgradeOutput:
    out: StartResourceProviderAgentUpgradeOutput = {}  # type: ignore[typeddict-item]
    if data.get("UpgradeStartedAt") is not None:
        import capo_backup_external.types._prelude.timestamp

        out["upgrade_started_at"] = (
            capo_backup_external.types._prelude.timestamp.deserialize_json(
                data["UpgradeStartedAt"]
            )
        )
    return out
