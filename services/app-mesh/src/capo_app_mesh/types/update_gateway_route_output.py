"""Generated from Smithy shape ``com.amazonaws.appmesh#UpdateGatewayRouteOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_app_mesh.errors import DeserializationError

if TYPE_CHECKING:
    import capo_app_mesh.types.gateway_route_data


class UpdateGatewayRouteOutput(TypedDict, closed=True):
    gateway_route: "capo_app_mesh.types.gateway_route_data.GatewayRouteData"
    """<p>A full description of the gateway route that was updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateGatewayRouteOutput:
    out: UpdateGatewayRouteOutput = {}  # type: ignore[typeddict-item]
    if data.get("gatewayRoute") is not None:
        import capo_app_mesh.types.gateway_route_data

        out["gateway_route"] = capo_app_mesh.types.gateway_route_data._deserialize_json(
            data["gatewayRoute"]
        )
    else:
        raise DeserializationError("UpdateGatewayRouteOutput.gateway_route required")
    return out
