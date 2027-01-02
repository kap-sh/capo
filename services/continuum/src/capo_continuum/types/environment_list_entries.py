"""Generated from Smithy shape ``com.amazonaws.continuum#EnvironmentListEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_continuum.types.environment_list_entry

EnvironmentListEntries: TypeAlias = list[
    "capo_continuum.types.environment_list_entry.EnvironmentListEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EnvironmentListEntries:
    import capo_continuum.types.environment_list_entry

    out: EnvironmentListEntries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_continuum.types.environment_list_entry._deserialize_json(item))
    return out
