"""Generated from Smithy shape ``com.amazonaws.assurance#InboundInvitationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.environment_arn
    import capo_assurance.types.invitation_status


class InboundInvitationSummary(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The full ARN of the environment that extended the invitation to you.</p>"""
    status: "capo_assurance.types.invitation_status.InvitationStatus"
    """<p>The current lifecycle state of the invitation.</p>"""
    expires_at: NotRequired["datetime.datetime"]
    """<p>The time when the invitation expires if not accepted. Present only while the invitation is PENDING.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: InboundInvitationSummary) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    import capo_assurance.types.invitation_status

    out["status"] = capo_assurance.types.invitation_status.serialize_cbor(
        value["status"]
    )
    if "expires_at" in value:
        import capo_assurance.types._prelude.timestamp

        out["expiresAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
            value["expires_at"]
        )
    return out


def deserialize_cbor(data: dict) -> InboundInvitationSummary:
    out: InboundInvitationSummary = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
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
    if data.get("expiresAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["expires_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["expiresAt"]
        )
    return out
