"""Generated from Smithy shape ``com.amazonaws.location#PutGeofenceRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_location.types.geofence_geometry
    import capo_location.types.id
    import capo_location.types.property_map
    import capo_location.types.resource_name


class PutGeofenceRequest(TypedDict, closed=True):
    collection_name: "capo_location.types.resource_name.ResourceName"
    """<p>The geofence collection to store the geofence in.</p>"""
    geofence_id: "capo_location.types.id.Id"
    """<p>An identifier for the geofence. For example, <code>ExampleGeofence-1</code>.</p>"""
    geometry: "capo_location.types.geofence_geometry.GeofenceGeometry"
    """<p>Contains the details to specify the position of the geofence. Can be a circle, a polygon, or a multipolygon. <code>Polygon</code> and <code>MultiPolygon</code> geometries can be defined using their respective parameters, or encoded in Geobuf format using the <code>Geobuf</code> parameter. Including multiple geometry types in the same request will return a validation error.</p> <note> <p>The geofence <code>Polygon</code> and <code>MultiPolygon</code> formats support a maximum of 1,000 total vertices. The <code>Geobuf</code> format supports a maximum of 100,000 vertices.</p> </note>"""
    geofence_properties: NotRequired["capo_location.types.property_map.PropertyMap"]
    """<p>Associates one of more properties with the geofence. A property is a key-value pair stored with the geofence and added to any geofence event triggered with that geofence.</p> <p>Format: <code>"key" : "value"</code> </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutGeofenceRequest) -> dict:
    out: dict = {}
    import capo_location.types.geofence_geometry

    out["Geometry"] = capo_location.types.geofence_geometry._serialize_json(
        value["geometry"]
    )
    if "geofence_properties" in value:
        import capo_location.types.property_map

        out["GeofenceProperties"] = capo_location.types.property_map._serialize_json(
            value["geofence_properties"]
        )
    return out


def _redact_sensitive(value: PutGeofenceRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "geometry" in value:
        import capo_location.types.geofence_geometry

        out["geometry"] = capo_location.types.geofence_geometry._redact_sensitive(
            value["geometry"]
        )
    if "geofence_properties" in value:
        out["geofence_properties"] = "*** Sensitive Data Redacted ***"
    return out
