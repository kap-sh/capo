"""Generated from Smithy shape ``com.amazonaws.appmesh#DeleteVirtualRouterOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_app_mesh.errors import DeserializationError

if TYPE_CHECKING:
    import capo_app_mesh.types.virtual_router_data


class DeleteVirtualRouterOutput(TypedDict, closed=True):
    virtual_router: "capo_app_mesh.types.virtual_router_data.VirtualRouterData"
    """<p>The virtual router that was deleted.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteVirtualRouterOutput:
    out: DeleteVirtualRouterOutput = {}  # type: ignore[typeddict-item]
    if data.get("virtualRouter") is not None:
        import capo_app_mesh.types.virtual_router_data

        out["virtual_router"] = (
            capo_app_mesh.types.virtual_router_data._deserialize_json(
                data["virtualRouter"]
            )
        )
    else:
        raise DeserializationError("DeleteVirtualRouterOutput.virtual_router required")
    return out
