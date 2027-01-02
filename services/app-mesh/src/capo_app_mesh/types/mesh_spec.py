"""Generated from Smithy shape ``com.amazonaws.appmesh#MeshSpec``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_app_mesh.types.egress_filter
    import capo_app_mesh.types.mesh_service_discovery


class MeshSpec(TypedDict, closed=True):
    egress_filter: NotRequired["capo_app_mesh.types.egress_filter.EgressFilter"]
    """<p>The egress filter rules for the service mesh.</p>"""
    service_discovery: NotRequired[
        "capo_app_mesh.types.mesh_service_discovery.MeshServiceDiscovery"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: MeshSpec) -> dict:
    out: dict = {}
    if "egress_filter" in value:
        import capo_app_mesh.types.egress_filter

        out["egressFilter"] = capo_app_mesh.types.egress_filter._serialize_json(
            value["egress_filter"]
        )
    if "service_discovery" in value:
        import capo_app_mesh.types.mesh_service_discovery

        out["serviceDiscovery"] = (
            capo_app_mesh.types.mesh_service_discovery._serialize_json(
                value["service_discovery"]
            )
        )
    return out


def _deserialize_json(data: dict) -> MeshSpec:
    out: MeshSpec = {}  # type: ignore[typeddict-item]
    if data.get("egressFilter") is not None:
        import capo_app_mesh.types.egress_filter

        out["egress_filter"] = capo_app_mesh.types.egress_filter._deserialize_json(
            data["egressFilter"]
        )
    if data.get("serviceDiscovery") is not None:
        import capo_app_mesh.types.mesh_service_discovery

        out["service_discovery"] = (
            capo_app_mesh.types.mesh_service_discovery._deserialize_json(
                data["serviceDiscovery"]
            )
        )
    return out
