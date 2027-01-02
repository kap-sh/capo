"""Generated from Smithy shape ``com.amazonaws.backupexternal#SizingBackupRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup_external.types.sizing_backup_rule

SizingBackupRuleList: TypeAlias = list[
    "capo_backup_external.types.sizing_backup_rule.SizingBackupRule"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SizingBackupRuleList) -> list:
    import capo_backup_external.types.sizing_backup_rule

    out: list = []
    for item in value:
        out.append(capo_backup_external.types.sizing_backup_rule._serialize_json(item))
    return out
