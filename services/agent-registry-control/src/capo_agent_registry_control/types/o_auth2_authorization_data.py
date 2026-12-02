"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#OAuth2AuthorizationData``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.authorization_attempt_id
    import capo_agent_registry_control.types.date_timestamp
    import capo_agent_registry_control.types.o_auth_authorization_url
    import capo_agent_registry_control.types.o_auth_user_id


class OAuth2AuthorizationData(TypedDict, closed=True):
    authorization_url: "capo_agent_registry_control.types.o_auth_authorization_url.OAuthAuthorizationUrl"
    """<p>The URL that the user opens to approve access. The link is valid for up to 10 minutes. Treat it as sensitive and give it only to the user who approves access.</p>"""
    user_id: NotRequired["capo_agent_registry_control.types.o_auth_user_id.OAuthUserId"]
    """<p>The AgentCore Identity user ID that the authorization is for. Store it with your signed-in user and pass it as <code>userIdentifier.userId</code> when your application calls <code>CompleteResourceTokenAuth</code>.</p>"""
    authorization_attempt_id: NotRequired[
        "capo_agent_registry_control.types.authorization_attempt_id.AuthorizationAttemptId"
    ]
    """<p>The identifier of this authorization attempt.</p>"""
    expires_at: NotRequired[
        "capo_agent_registry_control.types.date_timestamp.DateTimestamp"
    ]
    """<p>The timestamp when the authorization link expires, 10 minutes after the authorization started. A request that joins an authorization in progress gets less time, and the link might stop working shortly before this time.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: OAuth2AuthorizationData) -> dict:
    out: dict = {}
    out["authorizationUrl"] = value["authorization_url"]
    if "user_id" in value:
        out["userId"] = value["user_id"]
    if "authorization_attempt_id" in value:
        out["authorizationAttemptId"] = value["authorization_attempt_id"]
    if "expires_at" in value:
        import capo_agent_registry_control.types.date_timestamp

        out["expiresAt"] = (
            capo_agent_registry_control.types.date_timestamp.serialize_json(
                value["expires_at"]
            )
        )
    return out


def deserialize_json(data: dict) -> OAuth2AuthorizationData:
    out: OAuth2AuthorizationData = {}  # type: ignore[typeddict-item]
    if data.get("authorizationUrl") is not None:
        out["authorization_url"] = data["authorizationUrl"]
    else:
        out["authorization_url"] = ""
    if data.get("userId") is not None:
        out["user_id"] = data["userId"]
    if data.get("authorizationAttemptId") is not None:
        out["authorization_attempt_id"] = data["authorizationAttemptId"]
    if data.get("expiresAt") is not None:
        import capo_agent_registry_control.types.date_timestamp

        out["expires_at"] = (
            capo_agent_registry_control.types.date_timestamp.deserialize_json(
                data["expiresAt"]
            )
        )
    return out


def redact_sensitive(value: OAuth2AuthorizationData) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "authorization_url" in value:
        out["authorization_url"] = "*** Sensitive Data Redacted ***"
    if "user_id" in value:
        out["user_id"] = "*** Sensitive Data Redacted ***"
    return out
