"""Generated from Smithy shape ``com.amazonaws.workspaces#CreateAccountLinkInvitationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.aws_account
    import capo_workspaces.types.client_token


class CreateAccountLinkInvitationRequest(TypedDict, closed=True):
    target_account_id: "capo_workspaces.types.aws_account.AwsAccount"
    """<p>The identifier of the target account.</p>"""
    client_token: NotRequired["capo_workspaces.types.client_token.ClientToken"]
    """<p>A string of up to 64 ASCII characters that Amazon WorkSpaces uses to ensure idempotent creation.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateAccountLinkInvitationRequest) -> dict:
    out: dict = {}
    out["TargetAccountId"] = value["target_account_id"]
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateAccountLinkInvitationRequest) -> dict:
    out: dict = {}
    out["TargetAccountId"] = value["target_account_id"]
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out
