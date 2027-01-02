"""Generated from Smithy shape ``com.amazonaws.iot#Targets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.target

Targets: TypeAlias = list["capo_iot.types.target.Target"]


# --- restJson1 ser/de ---
def _serialize_json(value: Targets) -> list:
    return list(value)


def _deserialize_json(data: list) -> Targets:
    return [item for item in data if item is not None]
