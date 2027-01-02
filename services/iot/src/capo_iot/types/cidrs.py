"""Generated from Smithy shape ``com.amazonaws.iot#Cidrs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.cidr

Cidrs: TypeAlias = list["capo_iot.types.cidr.Cidr"]


# --- restJson1 ser/de ---
def _serialize_json(value: Cidrs) -> list:
    return list(value)


def _deserialize_json(data: list) -> Cidrs:
    return [item for item in data if item is not None]
