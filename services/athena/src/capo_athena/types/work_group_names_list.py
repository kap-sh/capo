"""Generated from Smithy shape ``com.amazonaws.athena#WorkGroupNamesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.work_group_name

WorkGroupNamesList: TypeAlias = list["capo_athena.types.work_group_name.WorkGroupName"]


# --- restJson1 ser/de ---
def _serialize_json(value: WorkGroupNamesList) -> list:
    return list(value)


def _deserialize_json(data: list) -> WorkGroupNamesList:
    return [item for item in data if item is not None]
