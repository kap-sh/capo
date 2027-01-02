"""Generated from Smithy shape ``com.amazonaws.appmesh#CreateRouteOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_app_mesh.errors import DeserializationError

if TYPE_CHECKING:
    import capo_app_mesh.types.route_data


class CreateRouteOutput(TypedDict, closed=True):
    route: "capo_app_mesh.types.route_data.RouteData"
    """<p>The full description of your mesh following the create call.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateRouteOutput:
    out: CreateRouteOutput = {}  # type: ignore[typeddict-item]
    if data.get("route") is not None:
        import capo_app_mesh.types.route_data

        out["route"] = capo_app_mesh.types.route_data._deserialize_json(data["route"])
    else:
        raise DeserializationError("CreateRouteOutput.route required")
    return out
