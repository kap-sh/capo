"""Generated from Smithy shape ``com.amazonaws.iotdeviceadvisor#SelectedTestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotdeviceadvisor.types.uuid

SelectedTestList: TypeAlias = list["capo_iotdeviceadvisor.types.uuid.UUID"]


# --- restJson1 ser/de ---
def _serialize_json(value: SelectedTestList) -> list:
    return list(value)


def _deserialize_json(data: list) -> SelectedTestList:
    return [item for item in data if item is not None]
