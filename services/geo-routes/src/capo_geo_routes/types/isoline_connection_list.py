"""Generated from Smithy shape ``com.amazonaws.georoutes#IsolineConnectionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.isoline_connection

IsolineConnectionList: TypeAlias = list[
    "capo_geo_routes.types.isoline_connection.IsolineConnection"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IsolineConnectionList:
    import capo_geo_routes.types.isoline_connection

    out: IsolineConnectionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_routes.types.isoline_connection._deserialize_json(item))
    return out


def _redact_sensitive(value: IsolineConnectionList) -> list[Any]:
    import capo_geo_routes.types.isoline_connection

    return [
        capo_geo_routes.types.isoline_connection._redact_sensitive(item)
        for item in value
    ]
