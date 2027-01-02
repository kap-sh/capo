"""Generated from Smithy shape ``com.amazonaws.appmesh#UpdateVirtualServiceOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_app_mesh.errors import DeserializationError

if TYPE_CHECKING:
    import capo_app_mesh.types.virtual_service_data


class UpdateVirtualServiceOutput(TypedDict, closed=True):
    virtual_service: "capo_app_mesh.types.virtual_service_data.VirtualServiceData"
    """<p>A full description of the virtual service that was updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateVirtualServiceOutput:
    out: UpdateVirtualServiceOutput = {}  # type: ignore[typeddict-item]
    if data.get("virtualService") is not None:
        import capo_app_mesh.types.virtual_service_data

        out["virtual_service"] = (
            capo_app_mesh.types.virtual_service_data._deserialize_json(
                data["virtualService"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateVirtualServiceOutput.virtual_service required"
        )
    return out
