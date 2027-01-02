"""Generated from Smithy shape ``com.amazonaws.assurance#InvitationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.invitation_status
    import capo_assurance.types.invitee_account_id


class InvitationSummary(TypedDict, closed=True):
    invitee_account_id: "capo_assurance.types.invitee_account_id.InviteeAccountId"
    """<p>The ID of the invited AWS account.</p>"""
    status: "capo_assurance.types.invitation_status.InvitationStatus"
    """<p>The current lifecycle state of the invitation.</p>"""
    expires_at: NotRequired["datetime.datetime"]
    """<p>The time when the invitation expires if not accepted. Present only while the invitation is PENDING.</p>"""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> InvitationSummary:
    out: InvitationSummary = {}  # type: ignore[typeddict-item]
    if data.get("inviteeAccountId") is not None:
        out["invitee_account_id"] = data["inviteeAccountId"]
    else:
        out["invitee_account_id"] = ""
    if data.get("status") is not None:
        import capo_assurance.types.invitation_status

        out["status"] = capo_assurance.types.invitation_status._deserialize_cbor(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_assurance.types.invitation_status.InvitationStatus", ""
        )
    if data.get("expiresAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["expires_at"] = capo_assurance.types._prelude.timestamp._deserialize_cbor(
            data["expiresAt"]
        )
    return out
