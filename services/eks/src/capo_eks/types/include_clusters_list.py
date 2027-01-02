"""Generated from Smithy shape ``com.amazonaws.eks#IncludeClustersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.string

IncludeClustersList: TypeAlias = list["capo_eks.types.string.String"]


# --- restJson1 ser/de ---
def _serialize_json(value: IncludeClustersList) -> list:
    return list(value)
