"""Generated from Smithy shape ``com.amazonaws.securityagent#GitHubResourceCapabilities``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.trigger_filter_groups


class GitHubResourceCapabilities(TypedDict, closed=True):
    trigger_filter_groups: NotRequired[
        "capo_securityagent.types.trigger_filter_groups.TriggerFilterGroups"
    ]
    """<p>The filter groups that control which pull request events start an automatic code review when <code>leaveComments</code> is enabled. A review starts when any group matches. If you omit this, a review starts on <code>PULL_REQUEST_READY_FOR_REVIEW</code> events.</p>"""
    leave_comments: NotRequired["bool"]
    """<p>Indicates whether the integration can leave comments on pull requests.</p>"""
    remediate_code: NotRequired["bool"]
    """<p>Indicates whether the integration can create code remediation pull requests.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GitHubResourceCapabilities) -> dict:
    out: dict = {}
    if "trigger_filter_groups" in value:
        import capo_securityagent.types.trigger_filter_groups

        out["triggerFilterGroups"] = (
            capo_securityagent.types.trigger_filter_groups._serialize_json(
                value["trigger_filter_groups"]
            )
        )
    if "leave_comments" in value:
        out["leaveComments"] = value["leave_comments"]
    if "remediate_code" in value:
        out["remediateCode"] = value["remediate_code"]
    return out


def _deserialize_json(data: dict) -> GitHubResourceCapabilities:
    out: GitHubResourceCapabilities = {}  # type: ignore[typeddict-item]
    if data.get("triggerFilterGroups") is not None:
        import capo_securityagent.types.trigger_filter_groups

        out["trigger_filter_groups"] = (
            capo_securityagent.types.trigger_filter_groups._deserialize_json(
                data["triggerFilterGroups"]
            )
        )
    if data.get("leaveComments") is not None:
        out["leave_comments"] = data["leaveComments"]
    if data.get("remediateCode") is not None:
        out["remediate_code"] = data["remediateCode"]
    return out
