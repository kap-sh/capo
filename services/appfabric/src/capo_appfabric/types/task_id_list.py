"""Generated from Smithy shape ``com.amazonaws.appfabric#TaskIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appfabric.types.uuid

TaskIdList: TypeAlias = list["capo_appfabric.types.uuid.UUID"]


# --- restJson1 ser/de ---
def _serialize_json(value: TaskIdList) -> list:
    return list(value)
