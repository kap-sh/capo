"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticConnectorOAuthConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_connector_url
    import capo_workspaces.types.o_auth_client_id
    import capo_workspaces.types.o_auth_scopes
    import capo_workspaces.types.secrets_manager_arn


class AgenticConnectorOAuthConfig(TypedDict, closed=True):
    client_id: NotRequired["capo_workspaces.types.o_auth_client_id.OAuthClientId"]
    """<p>The OAuth client ID.</p>"""
    client_secret_arn: NotRequired[
        "capo_workspaces.types.secrets_manager_arn.SecretsManagerArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret that holds the OAuth client secret.</p>"""
    scopes: NotRequired["capo_workspaces.types.o_auth_scopes.OAuthScopes"]
    """<p>The OAuth scopes to request.</p>"""
    authorization_url: NotRequired[
        "capo_workspaces.types.agentic_connector_url.AgenticConnectorUrl"
    ]
    """<p>The OAuth authorization URL.</p>"""
    token_url: NotRequired[
        "capo_workspaces.types.agentic_connector_url.AgenticConnectorUrl"
    ]
    """<p>The OAuth token URL.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AgenticConnectorOAuthConfig:
    out: AgenticConnectorOAuthConfig = {}  # type: ignore[typeddict-item]
    if data.get("ClientId") is not None:
        out["client_id"] = data["ClientId"]
    if data.get("ClientSecretArn") is not None:
        out["client_secret_arn"] = data["ClientSecretArn"]
    if data.get("Scopes") is not None:
        import capo_workspaces.types.o_auth_scopes

        out["scopes"] = capo_workspaces.types.o_auth_scopes._deserialize_aws_json_1_1(
            data["Scopes"]
        )
    if data.get("AuthorizationUrl") is not None:
        out["authorization_url"] = data["AuthorizationUrl"]
    if data.get("TokenUrl") is not None:
        out["token_url"] = data["TokenUrl"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AgenticConnectorOAuthConfig:
    out: AgenticConnectorOAuthConfig = {}  # type: ignore[typeddict-item]
    if data.get("ClientId") is not None:
        out["client_id"] = data["ClientId"]
    if data.get("ClientSecretArn") is not None:
        out["client_secret_arn"] = data["ClientSecretArn"]
    if data.get("Scopes") is not None:
        import capo_workspaces.types.o_auth_scopes

        out["scopes"] = capo_workspaces.types.o_auth_scopes._deserialize_cbor(
            data["Scopes"]
        )
    if data.get("AuthorizationUrl") is not None:
        out["authorization_url"] = data["AuthorizationUrl"]
    if data.get("TokenUrl") is not None:
        out["token_url"] = data["TokenUrl"]
    return out
