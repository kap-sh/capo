"""Generated from Smithy shape ``com.amazonaws.guardduty#KubernetesPermissionCheckedDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.boolean
    import capo_guardduty.types.string


class KubernetesPermissionCheckedDetails(TypedDict, closed=True):
    verb: NotRequired["capo_guardduty.types.string.String"]
    """<p>The verb component of the Kubernetes API call. For example, when you check whether or not you have the permission to call the <code>CreatePod</code> API, the verb component will be <code>Create</code>.</p>"""
    resource: NotRequired["capo_guardduty.types.string.String"]
    """<p>The Kubernetes resource with which your Kubernetes API call will interact.</p>"""
    namespace: NotRequired["capo_guardduty.types.string.String"]
    """<p>The namespace where the Kubernetes API action will take place.</p>"""
    allowed: NotRequired["capo_guardduty.types.boolean.Boolean"]
    """<p>Information whether the user has the permission to call the Kubernetes API.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> KubernetesPermissionCheckedDetails:
    out: KubernetesPermissionCheckedDetails = {}  # type: ignore[typeddict-item]
    if data.get("verb") is not None:
        out["verb"] = data["verb"]
    if data.get("resource") is not None:
        out["resource"] = data["resource"]
    if data.get("namespace") is not None:
        out["namespace"] = data["namespace"]
    if data.get("allowed") is not None:
        out["allowed"] = data["allowed"]
    return out
