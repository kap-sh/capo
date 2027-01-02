"""Generated from Smithy shape ``com.amazonaws.auditmanager#DelegationIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auditmanager.types.uuid

DelegationIds: TypeAlias = list["capo_auditmanager.types.uuid.UUID"]


# --- restJson1 ser/de ---
def _serialize_json(value: DelegationIds) -> list:
    return list(value)
