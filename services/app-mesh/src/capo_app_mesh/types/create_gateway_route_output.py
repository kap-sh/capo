"""Generated from Smithy shape ``com.amazonaws.appmesh#CreateGatewayRouteOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_app_mesh.errors import DeserializationError

if TYPE_CHECKING:
    import capo_app_mesh.types.gateway_route_data


class CreateGatewayRouteOutput(TypedDict, closed=True):
    gateway_route: "capo_app_mesh.types.gateway_route_data.GatewayRouteData"
    """<p>The full description of your gateway route following the create call.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateGatewayRouteOutput:
    out: CreateGatewayRouteOutput = {}  # type: ignore[typeddict-item]
    if data.get("gatewayRoute") is not None:
        import capo_app_mesh.types.gateway_route_data

        out["gateway_route"] = capo_app_mesh.types.gateway_route_data._deserialize_json(
            data["gatewayRoute"]
        )
    else:
        raise DeserializationError("CreateGatewayRouteOutput.gateway_route required")
    return out
