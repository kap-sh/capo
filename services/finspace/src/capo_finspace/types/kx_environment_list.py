"""Generated from Smithy shape ``com.amazonaws.finspace#KxEnvironmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_finspace.types.kx_environment

KxEnvironmentList: TypeAlias = list["capo_finspace.types.kx_environment.KxEnvironment"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> KxEnvironmentList:
    import capo_finspace.types.kx_environment

    out: KxEnvironmentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_finspace.types.kx_environment._deserialize_json(item))
    return out
