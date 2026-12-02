"""Generated from Smithy shape ``com.amazonaws.backupexternal#SizingBackupRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup_external.types.sizing_backup_rule

SizingBackupRuleList: TypeAlias = list[
    "capo_backup_external.types.sizing_backup_rule.SizingBackupRule"
]


# --- restJson1 ser/de ---
def serialize_json(value: SizingBackupRuleList) -> list:
    import capo_backup_external.types.sizing_backup_rule

    out: list = []
    for item in value:
        out.append(capo_backup_external.types.sizing_backup_rule.serialize_json(item))
    return out


def deserialize_json(data: list) -> SizingBackupRuleList:
    import capo_backup_external.types.sizing_backup_rule

    out: SizingBackupRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backup_external.types.sizing_backup_rule.deserialize_json(item))
    return out
