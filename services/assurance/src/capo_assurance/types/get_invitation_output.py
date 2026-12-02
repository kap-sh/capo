"""Generated from Smithy shape ``com.amazonaws.assurance#GetInvitationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.environment_arn
    import capo_assurance.types.iam_role_arn
    import capo_assurance.types.invitation_status
    import capo_assurance.types.invitee_account_id


class GetInvitationOutput(TypedDict, closed=True):
    environment_arn: NotRequired["capo_assurance.types.environment_arn.EnvironmentArn"]
    """<p>The ARN of the environment that extended the invitation to you. Use this value to identify the environment or owner account inviting you.</p>"""
    invitee_account_id: "capo_assurance.types.invitee_account_id.InviteeAccountId"
    """<p>The ID of the invited AWS account.</p>"""
    status: "capo_assurance.types.invitation_status.InvitationStatus"
    """<p>The current lifecycle state of the invitation.</p>"""
    role_arn: NotRequired["capo_assurance.types.iam_role_arn.IamRoleArn"]
    """<p>The ARN of the role that AWS Assurance assumes in the invitee account. Present only when status is ACTIVE.</p>"""
    created_at: "datetime.datetime"
    """<p>The time when you created the invitation. If you called <code>CreateInvitation</code> again after the invitation was rejected, revoked, or expired, this is the time of your most recent call.</p>"""
    expires_at: NotRequired["datetime.datetime"]
    """<p>The time when the invitation expires if not accepted.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The time when the invitation last changed state (accept, reject, or revoke).</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetInvitationOutput) -> dict:
    out: dict = {}
    if "environment_arn" in value:
        out["environmentArn"] = value["environment_arn"]
    out["inviteeAccountId"] = value["invitee_account_id"]
    import capo_assurance.types.invitation_status

    out["status"] = capo_assurance.types.invitation_status.serialize_cbor(
        value["status"]
    )
    if "role_arn" in value:
        out["roleArn"] = value["role_arn"]
    import capo_assurance.types._prelude.timestamp

    out["createdAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
        value["created_at"]
    )
    if "expires_at" in value:
        import capo_assurance.types._prelude.timestamp

        out["expiresAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
            value["expires_at"]
        )
    if "updated_at" in value:
        import capo_assurance.types._prelude.timestamp

        out["updatedAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
            value["updated_at"]
        )
    return out


def deserialize_cbor(data: dict) -> GetInvitationOutput:
    out: GetInvitationOutput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    if data.get("inviteeAccountId") is not None:
        out["invitee_account_id"] = data["inviteeAccountId"]
    else:
        out["invitee_account_id"] = ""
    if data.get("status") is not None:
        import capo_assurance.types.invitation_status

        out["status"] = capo_assurance.types.invitation_status.deserialize_cbor(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_assurance.types.invitation_status.InvitationStatus", ""
        )
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("createdAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["created_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("expiresAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["expires_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["expiresAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["updated_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["updatedAt"]
        )
    return out
