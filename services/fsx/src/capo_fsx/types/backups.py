"""Generated from Smithy shape ``com.amazonaws.fsx#Backups``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.backup

Backups: TypeAlias = list["capo_fsx.types.backup.Backup"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Backups:
    import capo_fsx.types.backup

    out: Backups = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fsx.types.backup._deserialize_aws_json_1_1(item))
    return out


def _redact_sensitive(value: Backups) -> list[Any]:
    import capo_fsx.types.backup

    return [capo_fsx.types.backup._redact_sensitive(item) for item in value]
