"""Generated from Smithy shape ``com.amazonaws.assurance#GetInvitationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.environment_arn
    import capo_assurance.types.invitee_account_id


class GetInvitationInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of the environment the invitation is for.</p>"""
    invitee_account_id: NotRequired[
        "capo_assurance.types.invitee_account_id.InviteeAccountId"
    ]
    """<p>The AWS account ID of the invited account. Supply this value when you are the environment owner reading a specific invitee's invitation. Omit it when you are the invited account reading your own invitation for the environment.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetInvitationInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    if "invitee_account_id" in value:
        out["inviteeAccountId"] = value["invitee_account_id"]
    return out


def deserialize_cbor(data: dict) -> GetInvitationInput:
    out: GetInvitationInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("inviteeAccountId") is not None:
        out["invitee_account_id"] = data["inviteeAccountId"]
    return out
