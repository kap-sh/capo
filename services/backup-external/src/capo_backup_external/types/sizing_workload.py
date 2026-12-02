"""Generated from Smithy shape ``com.amazonaws.backupexternal#SizingWorkload``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.sizing_backup_configuration


class SizingWorkload(TypedDict, closed=True):
    initial_size_ti_b: "float"
    """The initial size of the workload, in tebibytes (TiB)."""
    change_rate_percent: "float"
    """The percentage of the workload's data that changes each day."""
    annual_growth_rate_percent: "float"
    """The annual growth rate of the workload, as a percentage."""
    completion_window_minutes: NotRequired["int"]
    """The backup completion window for the workload, in minutes."""
    enable_copy_to_cloud: NotRequired["bool"]
    """Specifies whether copying backups to the cloud is included in the sizing calculation."""
    backup_configuration: "capo_backup_external.types.sizing_backup_configuration.SizingBackupConfiguration"
    """The backup configuration for the workload used in the sizing calculation."""


# --- restJson1 ser/de ---
def serialize_json(value: SizingWorkload) -> dict:
    out: dict = {}
    out["InitialSizeTiB"] = (
        "NaN"
        if value["initial_size_ti_b"] != value["initial_size_ti_b"]
        else "Infinity"
        if value["initial_size_ti_b"] == float("inf")
        else "-Infinity"
        if value["initial_size_ti_b"] == float("-inf")
        else value["initial_size_ti_b"]
    )
    out["ChangeRatePercent"] = (
        "NaN"
        if value["change_rate_percent"] != value["change_rate_percent"]
        else "Infinity"
        if value["change_rate_percent"] == float("inf")
        else "-Infinity"
        if value["change_rate_percent"] == float("-inf")
        else value["change_rate_percent"]
    )
    out["AnnualGrowthRatePercent"] = (
        "NaN"
        if value["annual_growth_rate_percent"] != value["annual_growth_rate_percent"]
        else "Infinity"
        if value["annual_growth_rate_percent"] == float("inf")
        else "-Infinity"
        if value["annual_growth_rate_percent"] == float("-inf")
        else value["annual_growth_rate_percent"]
    )
    if "completion_window_minutes" in value:
        out["CompletionWindowMinutes"] = value["completion_window_minutes"]
    if "enable_copy_to_cloud" in value:
        out["EnableCopyToCloud"] = value["enable_copy_to_cloud"]
    import capo_backup_external.types.sizing_backup_configuration

    out["BackupConfiguration"] = (
        capo_backup_external.types.sizing_backup_configuration.serialize_json(
            value["backup_configuration"]
        )
    )
    return out


def deserialize_json(data: dict) -> SizingWorkload:
    out: SizingWorkload = {}  # type: ignore[typeddict-item]
    if data.get("InitialSizeTiB") is not None:
        out["initial_size_ti_b"] = float(data["InitialSizeTiB"])
    else:
        out["initial_size_ti_b"] = 0.0
    if data.get("ChangeRatePercent") is not None:
        out["change_rate_percent"] = float(data["ChangeRatePercent"])
    else:
        out["change_rate_percent"] = 0.0
    if data.get("AnnualGrowthRatePercent") is not None:
        out["annual_growth_rate_percent"] = float(data["AnnualGrowthRatePercent"])
    else:
        out["annual_growth_rate_percent"] = 0.0
    if data.get("CompletionWindowMinutes") is not None:
        out["completion_window_minutes"] = data["CompletionWindowMinutes"]
    if data.get("EnableCopyToCloud") is not None:
        out["enable_copy_to_cloud"] = data["EnableCopyToCloud"]
    if data.get("BackupConfiguration") is not None:
        import capo_backup_external.types.sizing_backup_configuration

        out["backup_configuration"] = (
            capo_backup_external.types.sizing_backup_configuration.deserialize_json(
                data["BackupConfiguration"]
            )
        )
    else:
        out["backup_configuration"] = {"$unknown": {"name": ""}}
    return out
