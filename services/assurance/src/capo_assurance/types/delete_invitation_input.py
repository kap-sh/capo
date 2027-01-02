"""Generated from Smithy shape ``com.amazonaws.assurance#DeleteInvitationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.environment_arn
    import capo_assurance.types.invitee_account_id


class DeleteInvitationInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    invitee_account_id: "capo_assurance.types.invitee_account_id.InviteeAccountId"
    """<p>The invited or connected account whose invitation or connection to delete.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteInvitationInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["inviteeAccountId"] = value["invitee_account_id"]
    return out
