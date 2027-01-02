"""Generated from Smithy shape ``com.amazonaws.backupexternal#GetAgentUpgradeSettingsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.hour_of_day_utc


class GetAgentUpgradeSettingsOutput(TypedDict, closed=True):
    enable_auto_upgrade: "bool"
    """Specifies whether automatic agent upgrades are enabled for the appliance."""
    start_hour_utc: NotRequired[
        "capo_backup_external.types.hour_of_day_utc.HourOfDayUtc"
    ]
    end_hour_utc: NotRequired["capo_backup_external.types.hour_of_day_utc.HourOfDayUtc"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAgentUpgradeSettingsOutput:
    out: GetAgentUpgradeSettingsOutput = {}  # type: ignore[typeddict-item]
    if data.get("EnableAutoUpgrade") is not None:
        out["enable_auto_upgrade"] = data["EnableAutoUpgrade"]
    else:
        out["enable_auto_upgrade"] = False
    if data.get("StartHourUtc") is not None:
        out["start_hour_utc"] = data["StartHourUtc"]
    if data.get("EndHourUtc") is not None:
        out["end_hour_utc"] = data["EndHourUtc"]
    return out
