"""Generated from Smithy shape ``com.amazonaws.appmesh#CreateVirtualServiceOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_app_mesh.errors import DeserializationError

if TYPE_CHECKING:
    import capo_app_mesh.types.virtual_service_data


class CreateVirtualServiceOutput(TypedDict, closed=True):
    virtual_service: "capo_app_mesh.types.virtual_service_data.VirtualServiceData"
    """<p>The full description of your virtual service following the create call.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateVirtualServiceOutput:
    out: CreateVirtualServiceOutput = {}  # type: ignore[typeddict-item]
    if data.get("virtualService") is not None:
        import capo_app_mesh.types.virtual_service_data

        out["virtual_service"] = (
            capo_app_mesh.types.virtual_service_data._deserialize_json(
                data["virtualService"]
            )
        )
    else:
        raise DeserializationError(
            "CreateVirtualServiceOutput.virtual_service required"
        )
    return out
