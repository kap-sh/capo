"""Generated from Smithy shape ``com.amazonaws.guardduty#KubernetesUserDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.groups
    import capo_guardduty.types.impersonated_user
    import capo_guardduty.types.session_name_list
    import capo_guardduty.types.string


class KubernetesUserDetails(TypedDict, closed=True):
    username: NotRequired["capo_guardduty.types.string.String"]
    """<p>The username of the user who called the Kubernetes API.</p>"""
    uid: NotRequired["capo_guardduty.types.string.String"]
    """<p>The user ID of the user who called the Kubernetes API.</p>"""
    groups: NotRequired["capo_guardduty.types.groups.Groups"]
    """<p>The groups that include the user who called the Kubernetes API.</p>"""
    session_name: NotRequired["capo_guardduty.types.session_name_list.SessionNameList"]
    """<p>Entity that assumes the IAM role when Kubernetes RBAC permissions are assigned to that role.</p>"""
    impersonated_user: NotRequired[
        "capo_guardduty.types.impersonated_user.ImpersonatedUser"
    ]
    """<p>Information about the impersonated user.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> KubernetesUserDetails:
    out: KubernetesUserDetails = {}  # type: ignore[typeddict-item]
    if data.get("username") is not None:
        out["username"] = data["username"]
    if data.get("uid") is not None:
        out["uid"] = data["uid"]
    if data.get("groups") is not None:
        import capo_guardduty.types.groups

        out["groups"] = capo_guardduty.types.groups._deserialize_json(data["groups"])
    if data.get("sessionName") is not None:
        import capo_guardduty.types.session_name_list

        out["session_name"] = capo_guardduty.types.session_name_list._deserialize_json(
            data["sessionName"]
        )
    if data.get("impersonatedUser") is not None:
        import capo_guardduty.types.impersonated_user

        out["impersonated_user"] = (
            capo_guardduty.types.impersonated_user._deserialize_json(
                data["impersonatedUser"]
            )
        )
    return out
