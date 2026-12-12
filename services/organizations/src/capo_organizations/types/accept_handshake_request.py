"""Generated from Smithy shape ``com.amazonaws.organizations#AcceptHandshakeRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_organizations.types.handshake_id
    import capo_organizations.types.one_time_passcode


class AcceptHandshakeRequest(TypedDict, closed=True):
    handshake_id: "capo_organizations.types.handshake_id.HandshakeId"
    """<p>ID for the handshake that you want to accept.</p> <p>The <a href="http://wikipedia.org/wiki/regex">regex pattern</a> for handshake ID string requires "h-" followed by from 8 to 32 lowercase letters or digits.</p>"""
    one_time_passcode: NotRequired[
        "capo_organizations.types.one_time_passcode.OneTimePasscode"
    ]
    """<p>The one-time passcode that we sent to the primary email address of the invited account. Required only when the handshake's <code>Resources</code> includes a <code>VERIFICATION_METHOD</code> entry with the value <code>ONE_TIME_PASSCODE</code>. If you requested a new passcode, specify the most recent one. If you specify this parameter for a handshake that doesn't require a passcode, the operation fails with <code>ConstraintViolationException</code> and the reason <code>ONE_TIME_PASSCODE_NOT_APPLICABLE</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AcceptHandshakeRequest) -> dict:
    out: dict = {}
    out["HandshakeId"] = value["handshake_id"]
    if "one_time_passcode" in value:
        out["OneTimePasscode"] = value["one_time_passcode"]
    return out


def deserialize_aws_json_1_1(data: dict) -> AcceptHandshakeRequest:
    out: AcceptHandshakeRequest = {}  # type: ignore[typeddict-item]
    if data.get("HandshakeId") is not None:
        out["handshake_id"] = data["HandshakeId"]
    else:
        out["handshake_id"] = ""
    if data.get("OneTimePasscode") is not None:
        out["one_time_passcode"] = data["OneTimePasscode"]
    return out


def redact_sensitive(value: AcceptHandshakeRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "one_time_passcode" in value:
        out["one_time_passcode"] = "*** Sensitive Data Redacted ***"
    return out
