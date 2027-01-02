"""Generated from Smithy shape ``com.amazonaws.eks#AddonNamespaceConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.namespace


class AddonNamespaceConfigResponse(TypedDict, closed=True):
    namespace: NotRequired["capo_eks.types.namespace.namespace"]
    """<p>The name of the Kubernetes namespace where the addon is installed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AddonNamespaceConfigResponse:
    out: AddonNamespaceConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("namespace") is not None:
        out["namespace"] = data["namespace"]
    return out
