"""Generated from Smithy shape ``com.amazonaws.auditmanager#Roles``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auditmanager.types.role

Roles: TypeAlias = list["capo_auditmanager.types.role.Role"]


# --- restJson1 ser/de ---
def _serialize_json(value: Roles) -> list:
    import capo_auditmanager.types.role

    out: list = []
    for item in value:
        out.append(capo_auditmanager.types.role._serialize_json(item))
    return out


def _deserialize_json(data: list) -> Roles:
    import capo_auditmanager.types.role

    out: Roles = []
    for item in data:
        if item is None:
            continue
        out.append(capo_auditmanager.types.role._deserialize_json(item))
    return out
