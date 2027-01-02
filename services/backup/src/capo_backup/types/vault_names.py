"""Generated from Smithy shape ``com.amazonaws.backup#VaultNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.string

VaultNames: TypeAlias = list["capo_backup.types.string.string"]


# --- restJson1 ser/de ---
def _serialize_json(value: VaultNames) -> list:
    return list(value)


def _deserialize_json(data: list) -> VaultNames:
    return [item for item in data if item is not None]
