"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#AreaOfInterestGeometry``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_sagemaker_geospatial.errors import DeserializationError, SerializationError
from capo_sagemaker_geospatial.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.multi_polygon_geometry_input
    import capo_sagemaker_geospatial.types.polygon_geometry_input


class AreaOfInterestGeometryPolygonGeometryMember(TypedDict, closed=True):
    PolygonGeometry: (
        "capo_sagemaker_geospatial.types.polygon_geometry_input.PolygonGeometryInput"
    )


class AreaOfInterestGeometryMultiPolygonGeometryMember(TypedDict, closed=True):
    MultiPolygonGeometry: "capo_sagemaker_geospatial.types.multi_polygon_geometry_input.MultiPolygonGeometryInput"


AreaOfInterestGeometry: TypeAlias = (
    AreaOfInterestGeometryPolygonGeometryMember
    | AreaOfInterestGeometryMultiPolygonGeometryMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: AreaOfInterestGeometry) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"AreaOfInterestGeometry: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "PolygonGeometry" in value:
        import capo_sagemaker_geospatial.types.polygon_geometry_input

        return {
            "PolygonGeometry": capo_sagemaker_geospatial.types.polygon_geometry_input._serialize_json(
                value["PolygonGeometry"]
            )
        }
    elif "MultiPolygonGeometry" in value:
        import capo_sagemaker_geospatial.types.multi_polygon_geometry_input

        return {
            "MultiPolygonGeometry": capo_sagemaker_geospatial.types.multi_polygon_geometry_input._serialize_json(
                value["MultiPolygonGeometry"]
            )
        }
    else:
        raise SerializationError("AreaOfInterestGeometry: no variant present")


def _deserialize_json(data: dict) -> AreaOfInterestGeometry:
    if data.get("PolygonGeometry") is not None:
        import capo_sagemaker_geospatial.types.polygon_geometry_input

        return {
            "PolygonGeometry": capo_sagemaker_geospatial.types.polygon_geometry_input._deserialize_json(
                data["PolygonGeometry"]
            )
        }
    elif data.get("MultiPolygonGeometry") is not None:
        import capo_sagemaker_geospatial.types.multi_polygon_geometry_input

        return {
            "MultiPolygonGeometry": capo_sagemaker_geospatial.types.multi_polygon_geometry_input._deserialize_json(
                data["MultiPolygonGeometry"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("AreaOfInterestGeometry: no recognized variant key")


def _redact_sensitive(value: AreaOfInterestGeometry) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "PolygonGeometry" in value:
        import capo_sagemaker_geospatial.types.polygon_geometry_input

        out["PolygonGeometry"] = (
            capo_sagemaker_geospatial.types.polygon_geometry_input._redact_sensitive(
                value["PolygonGeometry"]
            )
        )
    if "MultiPolygonGeometry" in value:
        import capo_sagemaker_geospatial.types.multi_polygon_geometry_input

        out["MultiPolygonGeometry"] = (
            capo_sagemaker_geospatial.types.multi_polygon_geometry_input._redact_sensitive(
                value["MultiPolygonGeometry"]
            )
        )
    return out
