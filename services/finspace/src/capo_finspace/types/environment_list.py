"""Generated from Smithy shape ``com.amazonaws.finspace#EnvironmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_finspace.types.environment

EnvironmentList: TypeAlias = list["capo_finspace.types.environment.Environment"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EnvironmentList:
    import capo_finspace.types.environment

    out: EnvironmentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_finspace.types.environment._deserialize_json(item))
    return out
