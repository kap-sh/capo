"""Generated from Smithy shape ``com.amazonaws.eks#AddonNamespaceConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.namespace


class AddonNamespaceConfigRequest(TypedDict, closed=True):
    namespace: NotRequired["capo_eks.types.namespace.namespace"]
    """<p>The name of the Kubernetes namespace to install the addon in. Must be a valid RFC 1123 DNS label.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AddonNamespaceConfigRequest) -> dict:
    out: dict = {}
    if "namespace" in value:
        out["namespace"] = value["namespace"]
    return out
