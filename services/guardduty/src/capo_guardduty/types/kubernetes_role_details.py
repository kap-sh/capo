"""Generated from Smithy shape ``com.amazonaws.guardduty#KubernetesRoleDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string


class KubernetesRoleDetails(TypedDict, closed=True):
    kind: NotRequired["capo_guardduty.types.string.String"]
    """<p>The kind of role. For this API, the value of <code>kind</code> will be <code>Role</code>.</p>"""
    name: NotRequired["capo_guardduty.types.string.String"]
    """<p>The name of the Kubernetes role.</p>"""
    uid: NotRequired["capo_guardduty.types.string.String"]
    """<p>The unique identifier of the Kubernetes role name.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> KubernetesRoleDetails:
    out: KubernetesRoleDetails = {}  # type: ignore[typeddict-item]
    if data.get("kind") is not None:
        out["kind"] = data["kind"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("uid") is not None:
        out["uid"] = data["uid"]
    return out
