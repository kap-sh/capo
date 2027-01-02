"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#RemediationIssuesView``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_network_security_manager.errors import (
    DeserializationError,
)
from capo_network_security_manager.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_network_security_manager.types.not_visible_marker
    import capo_network_security_manager.types.remediation_issues


class RemediationIssuesViewIssuesMember(TypedDict, closed=True):
    issues: "capo_network_security_manager.types.remediation_issues.RemediationIssues"


class RemediationIssuesViewNotVisibleMember(TypedDict, closed=True):
    notVisible: (
        "capo_network_security_manager.types.not_visible_marker.NotVisibleMarker"
    )


RemediationIssuesView: TypeAlias = (
    RemediationIssuesViewIssuesMember
    | RemediationIssuesViewNotVisibleMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RemediationIssuesView:
    if data.get("issues") is not None:
        import capo_network_security_manager.types.remediation_issues

        return {
            "issues": capo_network_security_manager.types.remediation_issues._deserialize_json(
                data["issues"]
            )
        }
    elif data.get("notVisible") is not None:
        import capo_network_security_manager.types.not_visible_marker

        return {
            "notVisible": capo_network_security_manager.types.not_visible_marker._deserialize_json(
                data["notVisible"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("RemediationIssuesView: no recognized variant key")
