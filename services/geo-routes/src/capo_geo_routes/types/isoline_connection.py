"""Generated from Smithy shape ``com.amazonaws.georoutes#IsolineConnection``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_geo_routes.errors import DeserializationError

if TYPE_CHECKING:
    import capo_geo_routes.types.isoline_connection_geometry


class IsolineConnection(TypedDict, closed=True):
    from_polygon_index: "int"
    """<p>The index of the starting polygon in the isoline's <code>Geometries</code> list.</p>"""
    geometry: (
        "capo_geo_routes.types.isoline_connection_geometry.IsolineConnectionGeometry"
    )
    """<p>The shape of the connection, representing the actual path through the transportation network that links the polygons.</p>"""
    to_polygon_index: "int"
    """<p>The index of the ending polygon in the isoline's <code>Geometries</code> list.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IsolineConnection:
    out: IsolineConnection = {}  # type: ignore[typeddict-item]
    if data.get("FromPolygonIndex") is not None:
        out["from_polygon_index"] = data["FromPolygonIndex"]
    else:
        out["from_polygon_index"] = 0
    if data.get("Geometry") is not None:
        import capo_geo_routes.types.isoline_connection_geometry

        out["geometry"] = (
            capo_geo_routes.types.isoline_connection_geometry._deserialize_json(
                data["Geometry"]
            )
        )
    else:
        raise DeserializationError("IsolineConnection.geometry required")
    if data.get("ToPolygonIndex") is not None:
        out["to_polygon_index"] = data["ToPolygonIndex"]
    else:
        out["to_polygon_index"] = 0
    return out


def _redact_sensitive(value: IsolineConnection) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "geometry" in value:
        import capo_geo_routes.types.isoline_connection_geometry

        out["geometry"] = (
            capo_geo_routes.types.isoline_connection_geometry._redact_sensitive(
                value["geometry"]
            )
        )
    return out
