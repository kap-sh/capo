"""Generated from Smithy shape ``com.amazonaws.geoplaces#AdminNamesList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_places.types.admin_names

AdminNamesList: TypeAlias = list["capo_geo_places.types.admin_names.AdminNames"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AdminNamesList:
    import capo_geo_places.types.admin_names

    out: AdminNamesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_places.types.admin_names._deserialize_json(item))
    return out


def _redact_sensitive(value: AdminNamesList) -> list[Any]:
    import capo_geo_places.types.admin_names

    return [capo_geo_places.types.admin_names._redact_sensitive(item) for item in value]
