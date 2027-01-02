"""Generated from Smithy shape ``com.amazonaws.devopsagent#RemoteAgentBearerTokenConfig``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.token_value


class RemoteAgentBearerTokenConfig(TypedDict, closed=True):
    token_name: "str"
    """<p>User friendly bearer token name specified by end user.</p>"""
    token_value: "capo_devops_agent.types.token_value.TokenValue"
    """<p>Bearer token value in alphanumeric for authenticating with the service.</p>"""
    authorization_header: "str"
    """<p>HTTP header name to send the bearer token in requests to the service. Defaults to 'Authorization' per RFC 6750.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RemoteAgentBearerTokenConfig) -> dict:
    out: dict = {}
    out["tokenName"] = value["token_name"]
    out["tokenValue"] = value["token_value"]
    out["authorizationHeader"] = value.get("authorization_header", "Authorization")
    return out


def _redact_sensitive(value: RemoteAgentBearerTokenConfig) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "token_value" in value:
        out["token_value"] = "*** Sensitive Data Redacted ***"
    return out
