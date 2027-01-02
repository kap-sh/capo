"""Generated from Smithy shape ``com.amazonaws.appmesh#UpdateVirtualGatewayOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_app_mesh.errors import DeserializationError

if TYPE_CHECKING:
    import capo_app_mesh.types.virtual_gateway_data


class UpdateVirtualGatewayOutput(TypedDict, closed=True):
    virtual_gateway: "capo_app_mesh.types.virtual_gateway_data.VirtualGatewayData"
    """<p>A full description of the virtual gateway that was updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateVirtualGatewayOutput:
    out: UpdateVirtualGatewayOutput = {}  # type: ignore[typeddict-item]
    if data.get("virtualGateway") is not None:
        import capo_app_mesh.types.virtual_gateway_data

        out["virtual_gateway"] = (
            capo_app_mesh.types.virtual_gateway_data._deserialize_json(
                data["virtualGateway"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateVirtualGatewayOutput.virtual_gateway required"
        )
    return out
