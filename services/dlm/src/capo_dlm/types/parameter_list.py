"""Generated from Smithy shape ``com.amazonaws.dlm#ParameterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dlm.types.parameter

ParameterList: TypeAlias = list["capo_dlm.types.parameter.Parameter"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ParameterList:
    return [item for item in data if item is not None]
