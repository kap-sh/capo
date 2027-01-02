"""Generated from Smithy shape ``com.amazonaws.networkflowmonitor#KubernetesMetadata``."""

from typing_extensions import NotRequired, TypedDict


class KubernetesMetadata(TypedDict, closed=True):
    local_service_name: NotRequired["str"]
    """<p>The service name for a local resource.</p>"""
    local_pod_name: NotRequired["str"]
    """<p>The name of the pod for a local resource.</p>"""
    local_pod_namespace: NotRequired["str"]
    """<p>The namespace of the pod for a local resource.</p>"""
    remote_service_name: NotRequired["str"]
    """<p>The service name for a remote resource.</p>"""
    remote_pod_name: NotRequired["str"]
    """<p>The name of the pod for a remote resource.</p>"""
    remote_pod_namespace: NotRequired["str"]
    """<p>The namespace of the pod for a remote resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> KubernetesMetadata:
    out: KubernetesMetadata = {}  # type: ignore[typeddict-item]
    if data.get("localServiceName") is not None:
        out["local_service_name"] = data["localServiceName"]
    if data.get("localPodName") is not None:
        out["local_pod_name"] = data["localPodName"]
    if data.get("localPodNamespace") is not None:
        out["local_pod_namespace"] = data["localPodNamespace"]
    if data.get("remoteServiceName") is not None:
        out["remote_service_name"] = data["remoteServiceName"]
    if data.get("remotePodName") is not None:
        out["remote_pod_name"] = data["remotePodName"]
    if data.get("remotePodNamespace") is not None:
        out["remote_pod_namespace"] = data["remotePodNamespace"]
    return out
