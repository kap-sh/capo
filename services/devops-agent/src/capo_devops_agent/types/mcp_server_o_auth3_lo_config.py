"""Generated from Smithy shape ``com.amazonaws.devopsagent#MCPServerOAuth3LOConfig``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.client_id
    import capo_devops_agent.types.client_secret
    import capo_devops_agent.types.exchange_parameters
    import capo_devops_agent.types.scopes


class MCPServerOAuth3LOConfig(TypedDict, closed=True):
    client_name: NotRequired["str"]
    """<p>User friendly OAuth client name specified by end user.</p>"""
    client_id: "capo_devops_agent.types.client_id.ClientId"
    """<p>OAuth client ID for authenticating with the service.</p>"""
    exchange_parameters: NotRequired[
        "capo_devops_agent.types.exchange_parameters.ExchangeParameters"
    ]
    """<p>OAuth token exchange parameters for authenticating with the service.</p>"""
    return_to_endpoint: "str"
    """<p>The endpoint to return to after OAuth flow completes (must be AWS console domain)</p>"""
    authorization_url: "str"
    """<p>OAuth authorization URL for 3LO authentication.</p>"""
    exchange_url: "str"
    """<p>OAuth token exchange URL.</p>"""
    client_secret: NotRequired["capo_devops_agent.types.client_secret.ClientSecret"]
    """<p>OAuth client secret for authenticating with the service. Required for confidential clients or when PKCE is not supported. Optional for public clients using PKCE.</p>"""
    support_code_challenge: "bool"
    """<p>Whether the service supports PKCE (Proof Key for Code Exchange) for enhanced security during the OAuth flow.</p>"""
    scopes: NotRequired["capo_devops_agent.types.scopes.Scopes"]
    """<p>OAuth scopes for 3LO authentication. The service will always request scope offline_access.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MCPServerOAuth3LOConfig) -> dict:
    out: dict = {}
    if "client_name" in value:
        out["clientName"] = value["client_name"]
    out["clientId"] = value["client_id"]
    if "exchange_parameters" in value:
        import capo_devops_agent.types.exchange_parameters

        out["exchangeParameters"] = (
            capo_devops_agent.types.exchange_parameters._serialize_json(
                value["exchange_parameters"]
            )
        )
    out["returnToEndpoint"] = value["return_to_endpoint"]
    out["authorizationUrl"] = value["authorization_url"]
    out["exchangeUrl"] = value["exchange_url"]
    if "client_secret" in value:
        out["clientSecret"] = value["client_secret"]
    out["supportCodeChallenge"] = value.get("support_code_challenge", False)
    if "scopes" in value:
        import capo_devops_agent.types.scopes

        out["scopes"] = capo_devops_agent.types.scopes._serialize_json(value["scopes"])
    return out


def _redact_sensitive(value: MCPServerOAuth3LOConfig) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "client_id" in value:
        out["client_id"] = "*** Sensitive Data Redacted ***"
    if "exchange_parameters" in value:
        import capo_devops_agent.types.exchange_parameters

        out["exchange_parameters"] = (
            capo_devops_agent.types.exchange_parameters._redact_sensitive(
                value["exchange_parameters"]
            )
        )
    if "client_secret" in value:
        out["client_secret"] = "*** Sensitive Data Redacted ***"
    return out
