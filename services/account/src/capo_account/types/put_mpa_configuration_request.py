"""Generated from Smithy shape ``com.amazonaws.account#PutMpaConfigurationRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_account.types.mpa_approval_team_arn
    import capo_account.types.protected_actions_version
    import capo_account.types.requester_comment


class PutMpaConfigurationRequest(TypedDict, closed=True):
    mpa_approval_team_arn: "capo_account.types.mpa_approval_team_arn.MpaApprovalTeamArn"
    """<p>The Amazon Resource Name (ARN) of the multi-party approval team to associate with the account. The team must be an <code>AWS::MPA::ApprovalTeam</code> in the calling account, must be active, and must not be pending deletion. It must be different from the team that is currently associated with the account.</p>"""
    protected_actions_version: (
        "capo_account.types.protected_actions_version.ProtectedActionsVersion"
    )
    """<p>The version of protected actions to apply to the account. When you enable multi-party approval, including when you re-enable it after removing it, you must specify the newest version (<code>V1</code>). When you change an existing configuration, you can keep the current version or move to a newer version. You can't move to an older version.</p>"""
    client_token: NotRequired["str"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request with the same client token and the same parameters, the operation returns the result of the original request without an error and doesn't start new approval sessions. If you use the same client token with different parameters, the operation returns a <code>ConflictException</code>. Amazon Web Services SDKs generate a client token for you if you don't specify one.</p>"""
    requester_comment: NotRequired[
        "capo_account.types.requester_comment.RequesterComment"
    ]
    """<p>An optional comment, up to 200 characters, that the approvers see with the approval request. Use it to explain why you're making the change.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutMpaConfigurationRequest) -> dict:
    out: dict = {}
    out["MpaApprovalTeamArn"] = value["mpa_approval_team_arn"]
    out["ProtectedActionsVersion"] = value["protected_actions_version"]
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    if "requester_comment" in value:
        out["RequesterComment"] = value["requester_comment"]
    return out


def deserialize_json(data: dict) -> PutMpaConfigurationRequest:
    out: PutMpaConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("MpaApprovalTeamArn") is not None:
        out["mpa_approval_team_arn"] = data["MpaApprovalTeamArn"]
    else:
        out["mpa_approval_team_arn"] = ""
    if data.get("ProtectedActionsVersion") is not None:
        out["protected_actions_version"] = data["ProtectedActionsVersion"]
    else:
        out["protected_actions_version"] = ""
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("RequesterComment") is not None:
        out["requester_comment"] = data["RequesterComment"]
    return out


def redact_sensitive(value: PutMpaConfigurationRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "requester_comment" in value:
        out["requester_comment"] = "*** Sensitive Data Redacted ***"
    return out
