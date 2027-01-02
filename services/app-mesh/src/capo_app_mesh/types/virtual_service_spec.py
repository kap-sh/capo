"""Generated from Smithy shape ``com.amazonaws.appmesh#VirtualServiceSpec``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_app_mesh.types.virtual_service_provider


class VirtualServiceSpec(TypedDict, closed=True):
    provider: NotRequired[
        "capo_app_mesh.types.virtual_service_provider.VirtualServiceProvider"
    ]
    """<p>The App Mesh object that is acting as the provider for a virtual service. You can specify a single virtual node or virtual router.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VirtualServiceSpec) -> dict:
    out: dict = {}
    if "provider" in value:
        import capo_app_mesh.types.virtual_service_provider

        out["provider"] = capo_app_mesh.types.virtual_service_provider._serialize_json(
            value["provider"]
        )
    return out


def _deserialize_json(data: dict) -> VirtualServiceSpec:
    out: VirtualServiceSpec = {}  # type: ignore[typeddict-item]
    if data.get("provider") is not None:
        import capo_app_mesh.types.virtual_service_provider

        out["provider"] = (
            capo_app_mesh.types.virtual_service_provider._deserialize_json(
                data["provider"]
            )
        )
    return out
