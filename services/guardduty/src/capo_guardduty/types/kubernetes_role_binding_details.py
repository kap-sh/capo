"""Generated from Smithy shape ``com.amazonaws.guardduty#KubernetesRoleBindingDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string


class KubernetesRoleBindingDetails(TypedDict, closed=True):
    kind: NotRequired["capo_guardduty.types.string.String"]
    """<p>The kind of the role. For role binding, this value will be <code>RoleBinding</code>.</p>"""
    name: NotRequired["capo_guardduty.types.string.String"]
    """<p>The name of the <code>RoleBinding</code>.</p>"""
    uid: NotRequired["capo_guardduty.types.string.String"]
    """<p>The unique identifier of the role binding.</p>"""
    role_ref_name: NotRequired["capo_guardduty.types.string.String"]
    """<p>The name of the role being referenced. This must match the name of the <code>Role</code> or <code>ClusterRole</code> that you want to bind to.</p>"""
    role_ref_kind: NotRequired["capo_guardduty.types.string.String"]
    """<p>The type of the role being referenced. This could be either <code>Role</code> or <code>ClusterRole</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> KubernetesRoleBindingDetails:
    out: KubernetesRoleBindingDetails = {}  # type: ignore[typeddict-item]
    if data.get("kind") is not None:
        out["kind"] = data["kind"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("uid") is not None:
        out["uid"] = data["uid"]
    if data.get("roleRefName") is not None:
        out["role_ref_name"] = data["roleRefName"]
    if data.get("roleRefKind") is not None:
        out["role_ref_kind"] = data["roleRefKind"]
    return out
