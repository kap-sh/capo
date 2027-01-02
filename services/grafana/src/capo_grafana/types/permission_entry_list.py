"""Generated from Smithy shape ``com.amazonaws.grafana#PermissionEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_grafana.types.permission_entry

PermissionEntryList: TypeAlias = list[
    "capo_grafana.types.permission_entry.PermissionEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PermissionEntryList:
    import capo_grafana.types.permission_entry

    out: PermissionEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_grafana.types.permission_entry._deserialize_json(item))
    return out
