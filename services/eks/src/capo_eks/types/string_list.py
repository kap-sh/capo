"""Generated from Smithy shape ``com.amazonaws.eks#StringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.string

StringList: TypeAlias = list["capo_eks.types.string.String"]


# --- restJson1 ser/de ---
def _serialize_json(value: StringList) -> list:
    return list(value)


def _deserialize_json(data: list) -> StringList:
    return [item for item in data if item is not None]
