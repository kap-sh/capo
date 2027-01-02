"""Generated from Smithy shape ``com.amazonaws.iotsitewise#RedriveComputeNodeNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.resource_name

RedriveComputeNodeNameList: TypeAlias = list[
    "capo_iotsitewise.types.resource_name.ResourceName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RedriveComputeNodeNameList) -> list:
    return list(value)


def _deserialize_json(data: list) -> RedriveComputeNodeNameList:
    return [item for item in data if item is not None]
