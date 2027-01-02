"""Generated from Smithy shape ``com.amazonaws.supportapp#RegisterSlackWorkspaceForOrganizationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_support_app.types.account_type
    import capo_support_app.types.team_id
    import capo_support_app.types.team_name


class RegisterSlackWorkspaceForOrganizationResult(TypedDict, closed=True):
    team_id: NotRequired["capo_support_app.types.team_id.teamId"]
    """<p>The team ID in Slack. This ID uniquely identifies a Slack workspace, such as <code>T012ABCDEFG</code>.</p>"""
    team_name: NotRequired["capo_support_app.types.team_name.teamName"]
    """<p>The name of the Slack workspace.</p>"""
    account_type: NotRequired["capo_support_app.types.account_type.AccountType"]
    """<p>Whether the Amazon Web Services account is a management or member account that's part of an organization in Organizations.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RegisterSlackWorkspaceForOrganizationResult:
    out: RegisterSlackWorkspaceForOrganizationResult = {}  # type: ignore[typeddict-item]
    if data.get("teamId") is not None:
        out["team_id"] = data["teamId"]
    if data.get("teamName") is not None:
        out["team_name"] = data["teamName"]
    if data.get("accountType") is not None:
        out["account_type"] = data["accountType"]
    return out
