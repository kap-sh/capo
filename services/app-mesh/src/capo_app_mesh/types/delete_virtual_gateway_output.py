"""Generated from Smithy shape ``com.amazonaws.appmesh#DeleteVirtualGatewayOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_app_mesh.errors import DeserializationError

if TYPE_CHECKING:
    import capo_app_mesh.types.virtual_gateway_data


class DeleteVirtualGatewayOutput(TypedDict, closed=True):
    virtual_gateway: "capo_app_mesh.types.virtual_gateway_data.VirtualGatewayData"
    """<p>The virtual gateway that was deleted.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteVirtualGatewayOutput:
    out: DeleteVirtualGatewayOutput = {}  # type: ignore[typeddict-item]
    if data.get("virtualGateway") is not None:
        import capo_app_mesh.types.virtual_gateway_data

        out["virtual_gateway"] = (
            capo_app_mesh.types.virtual_gateway_data._deserialize_json(
                data["virtualGateway"]
            )
        )
    else:
        raise DeserializationError(
            "DeleteVirtualGatewayOutput.virtual_gateway required"
        )
    return out
