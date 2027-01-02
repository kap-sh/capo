"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#Invitation``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.invitation_message
    import capo_partnercentral_selling.types.payload
    import capo_partnercentral_selling.types.receiver


class Invitation(TypedDict, closed=True):
    message: "capo_partnercentral_selling.types.invitation_message.InvitationMessage"
    """<p>A message accompanying the invitation.</p>"""
    receiver: "capo_partnercentral_selling.types.receiver.Receiver"
    """<p>Specifies the partner that receives the invitation.</p>"""
    payload: "capo_partnercentral_selling.types.payload.Payload"
    """<p>Contains the details that the invitation carries, such as the opportunity or the account planning details that the partner receives.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Invitation) -> dict:
    out: dict = {}
    out["Message"] = value["message"]
    import capo_partnercentral_selling.types.receiver

    out["Receiver"] = (
        capo_partnercentral_selling.types.receiver._serialize_aws_json_1_0(
            value["receiver"]
        )
    )
    import capo_partnercentral_selling.types.payload

    out["Payload"] = capo_partnercentral_selling.types.payload._serialize_aws_json_1_0(
        value["payload"]
    )
    return out


def _redact_sensitive(value: Invitation) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "message" in value:
        out["message"] = "*** Sensitive Data Redacted ***"
    if "receiver" in value:
        import capo_partnercentral_selling.types.receiver

        out["receiver"] = capo_partnercentral_selling.types.receiver._redact_sensitive(
            value["receiver"]
        )
    if "payload" in value:
        import capo_partnercentral_selling.types.payload

        out["payload"] = capo_partnercentral_selling.types.payload._redact_sensitive(
            value["payload"]
        )
    return out
