"""Generated from Smithy shape ``com.amazonaws.backupexternal#SizingNasBackupConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.sizing_backup_rule_list
    import capo_backup_external.types.sizing_nas_data_profile


class SizingNasBackupConfiguration(TypedDict, closed=True):
    data_profile: (
        "capo_backup_external.types.sizing_nas_data_profile.SizingNasDataProfile"
    )
    """The data profile of the network-attached storage (NAS) workload used in the sizing calculation."""
    initial_file_count_in_millions: "float"
    """The initial number of files in the network-attached storage (NAS) workload, in millions."""
    backup_rules: (
        "capo_backup_external.types.sizing_backup_rule_list.SizingBackupRuleList"
    )
    """The backup rules used in the sizing calculation."""


# --- restJson1 ser/de ---
def serialize_json(value: SizingNasBackupConfiguration) -> dict:
    out: dict = {}
    import capo_backup_external.types.sizing_nas_data_profile

    out["DataProfile"] = (
        capo_backup_external.types.sizing_nas_data_profile.serialize_json(
            value["data_profile"]
        )
    )
    out["InitialFileCountInMillions"] = (
        "NaN"
        if value["initial_file_count_in_millions"]
        != value["initial_file_count_in_millions"]
        else "Infinity"
        if value["initial_file_count_in_millions"] == float("inf")
        else "-Infinity"
        if value["initial_file_count_in_millions"] == float("-inf")
        else value["initial_file_count_in_millions"]
    )
    import capo_backup_external.types.sizing_backup_rule_list

    out["BackupRules"] = (
        capo_backup_external.types.sizing_backup_rule_list.serialize_json(
            value["backup_rules"]
        )
    )
    return out


def deserialize_json(data: dict) -> SizingNasBackupConfiguration:
    out: SizingNasBackupConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("DataProfile") is not None:
        import capo_backup_external.types.sizing_nas_data_profile

        out["data_profile"] = (
            capo_backup_external.types.sizing_nas_data_profile.deserialize_json(
                data["DataProfile"]
            )
        )
    else:
        import typing

        out["data_profile"] = typing.cast(
            "capo_backup_external.types.sizing_nas_data_profile.SizingNasDataProfile",
            "",
        )
    if data.get("InitialFileCountInMillions") is not None:
        out["initial_file_count_in_millions"] = float(
            data["InitialFileCountInMillions"]
        )
    else:
        out["initial_file_count_in_millions"] = 0.0
    if data.get("BackupRules") is not None:
        import capo_backup_external.types.sizing_backup_rule_list

        out["backup_rules"] = (
            capo_backup_external.types.sizing_backup_rule_list.deserialize_json(
                data["BackupRules"]
            )
        )
    else:
        out["backup_rules"] = []
    return out
