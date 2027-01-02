"""Generated from Smithy shape ``com.amazonaws.backup#BackupRules``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.backup_rule

BackupRules: TypeAlias = list["capo_backup.types.backup_rule.BackupRule"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BackupRules:
    import capo_backup.types.backup_rule

    out: BackupRules = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backup.types.backup_rule._deserialize_json(item))
    return out


def _redact_sensitive(value: BackupRules) -> list[Any]:
    import capo_backup.types.backup_rule

    return [capo_backup.types.backup_rule._redact_sensitive(item) for item in value]
