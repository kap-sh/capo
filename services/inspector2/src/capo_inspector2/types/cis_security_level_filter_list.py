"""Generated from Smithy shape ``com.amazonaws.inspector2#CisSecurityLevelFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.cis_security_level_filter

CisSecurityLevelFilterList: TypeAlias = list[
    "capo_inspector2.types.cis_security_level_filter.CisSecurityLevelFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CisSecurityLevelFilterList) -> list:
    import capo_inspector2.types.cis_security_level_filter

    out: list = []
    for item in value:
        out.append(
            capo_inspector2.types.cis_security_level_filter._serialize_json(item)
        )
    return out
