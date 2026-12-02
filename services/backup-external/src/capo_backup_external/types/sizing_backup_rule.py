"""Generated from Smithy shape ``com.amazonaws.backupexternal#SizingBackupRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.sizing_interval_unit


class SizingBackupRule(TypedDict, closed=True):
    frequency: NotRequired["int"]
    """The interval between backups, in the units specified by `FrequencyUnit`. Specify `Frequency` and `FrequencyUnit` together."""
    frequency_unit: NotRequired[
        "capo_backup_external.types.sizing_interval_unit.SizingIntervalUnit"
    ]
    """The unit of the backup frequency specified by `Frequency`."""
    delete_after_days: NotRequired["int"]
    """The backup retention period used in the sizing calculation, in days."""
    enable_continuous_backup: NotRequired["bool"]
    """Specifies whether continuous backup is included in the sizing calculation."""
    log_backup_frequency_in_minutes: NotRequired["int"]
    """The interval between log backups used in the sizing calculation, in minutes."""


# --- restJson1 ser/de ---
def serialize_json(value: SizingBackupRule) -> dict:
    out: dict = {}
    if "frequency" in value:
        out["Frequency"] = value["frequency"]
    if "frequency_unit" in value:
        import capo_backup_external.types.sizing_interval_unit

        out["FrequencyUnit"] = (
            capo_backup_external.types.sizing_interval_unit.serialize_json(
                value["frequency_unit"]
            )
        )
    if "delete_after_days" in value:
        out["DeleteAfterDays"] = value["delete_after_days"]
    if "enable_continuous_backup" in value:
        out["EnableContinuousBackup"] = value["enable_continuous_backup"]
    if "log_backup_frequency_in_minutes" in value:
        out["LogBackupFrequencyInMinutes"] = value["log_backup_frequency_in_minutes"]
    return out


def deserialize_json(data: dict) -> SizingBackupRule:
    out: SizingBackupRule = {}  # type: ignore[typeddict-item]
    if data.get("Frequency") is not None:
        out["frequency"] = data["Frequency"]
    if data.get("FrequencyUnit") is not None:
        import capo_backup_external.types.sizing_interval_unit

        out["frequency_unit"] = (
            capo_backup_external.types.sizing_interval_unit.deserialize_json(
                data["FrequencyUnit"]
            )
        )
    if data.get("DeleteAfterDays") is not None:
        out["delete_after_days"] = data["DeleteAfterDays"]
    if data.get("EnableContinuousBackup") is not None:
        out["enable_continuous_backup"] = data["EnableContinuousBackup"]
    if data.get("LogBackupFrequencyInMinutes") is not None:
        out["log_backup_frequency_in_minutes"] = data["LogBackupFrequencyInMinutes"]
    return out
