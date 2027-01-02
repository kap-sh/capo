"""Generated from Smithy shape ``com.amazonaws.backup#BackupRulesInput``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.backup_rule_input

BackupRulesInput: TypeAlias = list[
    "capo_backup.types.backup_rule_input.BackupRuleInput"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BackupRulesInput) -> list:
    import capo_backup.types.backup_rule_input

    out: list = []
    for item in value:
        out.append(capo_backup.types.backup_rule_input._serialize_json(item))
    return out


def _redact_sensitive(value: BackupRulesInput) -> list[Any]:
    import capo_backup.types.backup_rule_input

    return [
        capo_backup.types.backup_rule_input._redact_sensitive(item) for item in value
    ]
