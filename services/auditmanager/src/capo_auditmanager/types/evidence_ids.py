"""Generated from Smithy shape ``com.amazonaws.auditmanager#EvidenceIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auditmanager.types.uuid

EvidenceIds: TypeAlias = list["capo_auditmanager.types.uuid.UUID"]


# --- restJson1 ser/de ---
def _serialize_json(value: EvidenceIds) -> list:
    return list(value)


def _deserialize_json(data: list) -> EvidenceIds:
    return [item for item in data if item is not None]
