"""Generated from Smithy shape ``com.amazonaws.taxsettings#Authorities``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_taxsettings.types.authority

Authorities: TypeAlias = list["capo_taxsettings.types.authority.Authority"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Authorities:
    import capo_taxsettings.types.authority

    out: Authorities = []
    for item in data:
        if item is None:
            continue
        out.append(capo_taxsettings.types.authority._deserialize_json(item))
    return out
