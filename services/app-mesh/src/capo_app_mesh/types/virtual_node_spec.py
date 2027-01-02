"""Generated from Smithy shape ``com.amazonaws.appmesh#VirtualNodeSpec``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_app_mesh.types.backend_defaults
    import capo_app_mesh.types.backends
    import capo_app_mesh.types.listeners
    import capo_app_mesh.types.logging
    import capo_app_mesh.types.service_discovery


class VirtualNodeSpec(TypedDict, closed=True):
    service_discovery: NotRequired[
        "capo_app_mesh.types.service_discovery.ServiceDiscovery"
    ]
    """<p>The service discovery information for the virtual node. If your virtual node does not expect ingress traffic, you can omit this parameter. If you specify a <code>listener</code>, then you must specify service discovery information.</p>"""
    listeners: NotRequired["capo_app_mesh.types.listeners.Listeners"]
    """<p>The listener that the virtual node is expected to receive inbound traffic from. You can specify one listener.</p>"""
    backends: NotRequired["capo_app_mesh.types.backends.Backends"]
    """<p>The backends that the virtual node is expected to send outbound traffic to.</p>"""
    backend_defaults: NotRequired[
        "capo_app_mesh.types.backend_defaults.BackendDefaults"
    ]
    """<p>A reference to an object that represents the defaults for backends.</p>"""
    logging: NotRequired["capo_app_mesh.types.logging.Logging"]
    """<p>The inbound and outbound access logging information for the virtual node.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VirtualNodeSpec) -> dict:
    out: dict = {}
    if "service_discovery" in value:
        import capo_app_mesh.types.service_discovery

        out["serviceDiscovery"] = capo_app_mesh.types.service_discovery._serialize_json(
            value["service_discovery"]
        )
    if "listeners" in value:
        import capo_app_mesh.types.listeners

        out["listeners"] = capo_app_mesh.types.listeners._serialize_json(
            value["listeners"]
        )
    if "backends" in value:
        import capo_app_mesh.types.backends

        out["backends"] = capo_app_mesh.types.backends._serialize_json(
            value["backends"]
        )
    if "backend_defaults" in value:
        import capo_app_mesh.types.backend_defaults

        out["backendDefaults"] = capo_app_mesh.types.backend_defaults._serialize_json(
            value["backend_defaults"]
        )
    if "logging" in value:
        import capo_app_mesh.types.logging

        out["logging"] = capo_app_mesh.types.logging._serialize_json(value["logging"])
    return out


def _deserialize_json(data: dict) -> VirtualNodeSpec:
    out: VirtualNodeSpec = {}  # type: ignore[typeddict-item]
    if data.get("serviceDiscovery") is not None:
        import capo_app_mesh.types.service_discovery

        out["service_discovery"] = (
            capo_app_mesh.types.service_discovery._deserialize_json(
                data["serviceDiscovery"]
            )
        )
    if data.get("listeners") is not None:
        import capo_app_mesh.types.listeners

        out["listeners"] = capo_app_mesh.types.listeners._deserialize_json(
            data["listeners"]
        )
    if data.get("backends") is not None:
        import capo_app_mesh.types.backends

        out["backends"] = capo_app_mesh.types.backends._deserialize_json(
            data["backends"]
        )
    if data.get("backendDefaults") is not None:
        import capo_app_mesh.types.backend_defaults

        out["backend_defaults"] = (
            capo_app_mesh.types.backend_defaults._deserialize_json(
                data["backendDefaults"]
            )
        )
    if data.get("logging") is not None:
        import capo_app_mesh.types.logging

        out["logging"] = capo_app_mesh.types.logging._deserialize_json(data["logging"])
    return out
