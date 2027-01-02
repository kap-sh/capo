"""Generated from Smithy shape ``com.amazonaws.auditmanager#ChangeLogs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auditmanager.types.change_log

ChangeLogs: TypeAlias = list["capo_auditmanager.types.change_log.ChangeLog"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ChangeLogs:
    import capo_auditmanager.types.change_log

    out: ChangeLogs = []
    for item in data:
        if item is None:
            continue
        out.append(capo_auditmanager.types.change_log._deserialize_json(item))
    return out
