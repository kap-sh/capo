"""Generated from Smithy shape ``com.amazonaws.emrcontainers#EksInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.kubernetes_namespace
    import capo_emr_containers.types.node_label_string


class EksInfo(TypedDict, closed=True):
    namespace: NotRequired[
        "capo_emr_containers.types.kubernetes_namespace.KubernetesNamespace"
    ]
    """<p>The namespaces of the Amazon EKS cluster.</p>"""
    node_label: NotRequired[
        "capo_emr_containers.types.node_label_string.NodeLabelString"
    ]
    """<p>The nodeLabel of the nodes where the resources of this virtual cluster can get scheduled. It requires relevant scaling and policy engine addons.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EksInfo) -> dict:
    out: dict = {}
    if "namespace" in value:
        out["namespace"] = value["namespace"]
    if "node_label" in value:
        out["nodeLabel"] = value["node_label"]
    return out


def _deserialize_json(data: dict) -> EksInfo:
    out: EksInfo = {}  # type: ignore[typeddict-item]
    if data.get("namespace") is not None:
        out["namespace"] = data["namespace"]
    if data.get("nodeLabel") is not None:
        out["node_label"] = data["nodeLabel"]
    return out
