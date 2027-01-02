"""Generated from Smithy shape ``com.amazonaws.guardduty#Session``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.mfa_status
    import capo_guardduty.types.string
    import capo_guardduty.types.timestamp


class Session(TypedDict, closed=True):
    uid: NotRequired["capo_guardduty.types.string.String"]
    """<p>The unique identifier of the session.</p>"""
    mfa_status: NotRequired["capo_guardduty.types.mfa_status.MfaStatus"]
    """<p>Indicates whether or not multi-factor authencation (MFA) was used during authentication.</p> <p>In Amazon Web Services CloudTrail, you can find this value as <code>userIdentity.sessionContext.attributes.mfaAuthenticated</code>.</p>"""
    created_time: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>The timestamp for when the session was created.</p> <p>In Amazon Web Services CloudTrail, you can find this value as <code>userIdentity.sessionContext.attributes.creationDate</code>.</p>"""
    issuer: NotRequired["capo_guardduty.types.string.String"]
    """<p>Identifier of the session issuer.</p> <p>In Amazon Web Services CloudTrail, you can find this value as <code>userIdentity.sessionContext.sessionIssuer.arn</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Session:
    out: Session = {}  # type: ignore[typeddict-item]
    if data.get("uid") is not None:
        out["uid"] = data["uid"]
    if data.get("mfaStatus") is not None:
        import capo_guardduty.types.mfa_status

        out["mfa_status"] = capo_guardduty.types.mfa_status._deserialize_json(
            data["mfaStatus"]
        )
    if data.get("createdTime") is not None:
        import capo_guardduty.types.timestamp

        out["created_time"] = capo_guardduty.types.timestamp._deserialize_json(
            data["createdTime"]
        )
    if data.get("issuer") is not None:
        out["issuer"] = data["issuer"]
    return out
