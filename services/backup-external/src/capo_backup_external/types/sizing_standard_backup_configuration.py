"""Generated from Smithy shape ``com.amazonaws.backupexternal#SizingStandardBackupConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.sizing_backup_rule_list


class SizingStandardBackupConfiguration(TypedDict, closed=True):
    backup_rules: (
        "capo_backup_external.types.sizing_backup_rule_list.SizingBackupRuleList"
    )
    """The backup rules used in the sizing calculation."""


# --- restJson1 ser/de ---
def _serialize_json(value: SizingStandardBackupConfiguration) -> dict:
    out: dict = {}
    import capo_backup_external.types.sizing_backup_rule_list

    out["BackupRules"] = (
        capo_backup_external.types.sizing_backup_rule_list._serialize_json(
            value["backup_rules"]
        )
    )
    return out
