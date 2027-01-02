"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteMatrixOrigin``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_geo_routes.types.position
    import capo_geo_routes.types.route_matrix_origin_options


class RouteMatrixOrigin(TypedDict, closed=True):
    options: NotRequired[
        "capo_geo_routes.types.route_matrix_origin_options.RouteMatrixOriginOptions"
    ]
    """<p> Origin related options. Not supported in <code>ap-southeast-1</code> and <code>ap-southeast-5</code> regions for <a href="https://docs.aws.amazon.com/location/latest/developerguide/GrabMaps.html">GrabMaps</a> customers. </p>"""
    position: "capo_geo_routes.types.position.Position"
    """<p>Position in World Geodetic System (WGS 84) format: [longitude, latitude].</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RouteMatrixOrigin) -> dict:
    out: dict = {}
    if "options" in value:
        import capo_geo_routes.types.route_matrix_origin_options

        out["Options"] = (
            capo_geo_routes.types.route_matrix_origin_options._serialize_json(
                value["options"]
            )
        )
    import capo_geo_routes.types.position

    out["Position"] = capo_geo_routes.types.position._serialize_json(value["position"])
    return out


def _redact_sensitive(value: RouteMatrixOrigin) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "options" in value:
        import capo_geo_routes.types.route_matrix_origin_options

        out["options"] = (
            capo_geo_routes.types.route_matrix_origin_options._redact_sensitive(
                value["options"]
            )
        )
    if "position" in value:
        out["position"] = "*** Sensitive Data Redacted ***"
    return out
