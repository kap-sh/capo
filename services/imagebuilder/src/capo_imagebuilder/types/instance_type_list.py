"""Generated from Smithy shape ``com.amazonaws.imagebuilder#InstanceTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.instance_type

InstanceTypeList: TypeAlias = list["capo_imagebuilder.types.instance_type.InstanceType"]


# --- restJson1 ser/de ---
def _serialize_json(value: InstanceTypeList) -> list:
    return list(value)


def _deserialize_json(data: list) -> InstanceTypeList:
    return [item for item in data if item is not None]
