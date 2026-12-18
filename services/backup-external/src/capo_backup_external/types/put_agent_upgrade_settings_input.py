"""Generated from Smithy shape ``com.amazonaws.backupexternal#PutAgentUpgradeSettingsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.appliance_arn
    import capo_backup_external.types.hour_of_day_utc


class PutAgentUpgradeSettingsInput(TypedDict, closed=True):
    appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn"
    """The Amazon Resource Name (ARN) of the appliance."""
    enable_auto_upgrade: "bool"
    """Specifies whether automatic agent upgrades are enabled for the appliance."""
    start_hour_utc: NotRequired[
        "capo_backup_external.types.hour_of_day_utc.HourOfDayUtc"
    ]
    end_hour_utc: NotRequired["capo_backup_external.types.hour_of_day_utc.HourOfDayUtc"]


# --- restJson1 ser/de ---
def serialize_json(value: PutAgentUpgradeSettingsInput) -> dict:
    out: dict = {}
    out["EnableAutoUpgrade"] = value["enable_auto_upgrade"]
    if "start_hour_utc" in value:
        out["StartHourUtc"] = value["start_hour_utc"]
    if "end_hour_utc" in value:
        out["EndHourUtc"] = value["end_hour_utc"]
    return out


def deserialize_json(data: dict) -> PutAgentUpgradeSettingsInput:
    out: PutAgentUpgradeSettingsInput = {}  # type: ignore[typeddict-item]
    if data.get("ApplianceArn") is not None:
        out["appliance_arn"] = data["ApplianceArn"]
    else:
        out["appliance_arn"] = ""
    if data.get("EnableAutoUpgrade") is not None:
        out["enable_auto_upgrade"] = data["EnableAutoUpgrade"]
    else:
        out["enable_auto_upgrade"] = False
    if data.get("StartHourUtc") is not None:
        out["start_hour_utc"] = data["StartHourUtc"]
    if data.get("EndHourUtc") is not None:
        out["end_hour_utc"] = data["EndHourUtc"]
    return out
