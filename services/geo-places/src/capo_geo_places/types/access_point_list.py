"""Generated from Smithy shape ``com.amazonaws.geoplaces#AccessPointList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_places.types.access_point

AccessPointList: TypeAlias = list["capo_geo_places.types.access_point.AccessPoint"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AccessPointList:
    import capo_geo_places.types.access_point

    out: AccessPointList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_places.types.access_point._deserialize_json(item))
    return out


def _redact_sensitive(value: AccessPointList) -> list[Any]:
    import capo_geo_places.types.access_point

    return [
        capo_geo_places.types.access_point._redact_sensitive(item) for item in value
    ]
