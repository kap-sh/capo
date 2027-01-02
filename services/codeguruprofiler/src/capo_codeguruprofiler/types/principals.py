"""Generated from Smithy shape ``com.amazonaws.codeguruprofiler#Principals``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguruprofiler.types.principal

Principals: TypeAlias = list["capo_codeguruprofiler.types.principal.Principal"]


# --- restJson1 ser/de ---
def _serialize_json(value: Principals) -> list:
    return list(value)
