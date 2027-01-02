"""Generated from Smithy shape ``com.amazonaws.backup#ComplianceResourceIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.string

ComplianceResourceIdList: TypeAlias = list["capo_backup.types.string.string"]


# --- restJson1 ser/de ---
def _serialize_json(value: ComplianceResourceIdList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ComplianceResourceIdList:
    return [item for item in data if item is not None]
