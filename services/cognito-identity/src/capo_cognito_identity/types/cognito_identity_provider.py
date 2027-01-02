"""Generated from Smithy shape ``com.amazonaws.cognitoidentity#CognitoIdentityProvider``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity.types.cognito_identity_provider_client_id
    import capo_cognito_identity.types.cognito_identity_provider_name
    import capo_cognito_identity.types.cognito_identity_provider_token_check


class CognitoIdentityProvider(TypedDict, closed=True):
    provider_name: NotRequired[
        "capo_cognito_identity.types.cognito_identity_provider_name.CognitoIdentityProviderName"
    ]
    """<p>The provider name for an Amazon Cognito user pool. For example, <code>cognito-idp.us-east-1.amazonaws.com/us-east-1_123456789</code>.</p>"""
    client_id: NotRequired[
        "capo_cognito_identity.types.cognito_identity_provider_client_id.CognitoIdentityProviderClientId"
    ]
    """<p>The client ID for the Amazon Cognito user pool.</p>"""
    server_side_token_check: NotRequired[
        "capo_cognito_identity.types.cognito_identity_provider_token_check.CognitoIdentityProviderTokenCheck"
    ]
    """<p>TRUE if server-side token validation is enabled for the identity provider’s token.</p> <p>Once you set <code>ServerSideTokenCheck</code> to TRUE for an identity pool, that identity pool will check with the integrated user pools to make sure that the user has not been globally signed out or deleted before the identity pool provides an OIDC token or Amazon Web Services credentials for the user.</p> <p>If the user is signed out or deleted, the identity pool will return a 400 Not Authorized error.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CognitoIdentityProvider) -> dict:
    out: dict = {}
    if "provider_name" in value:
        out["ProviderName"] = value["provider_name"]
    if "client_id" in value:
        out["ClientId"] = value["client_id"]
    if "server_side_token_check" in value:
        out["ServerSideTokenCheck"] = value["server_side_token_check"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> CognitoIdentityProvider:
    out: CognitoIdentityProvider = {}  # type: ignore[typeddict-item]
    if data.get("ProviderName") is not None:
        out["provider_name"] = data["ProviderName"]
    if data.get("ClientId") is not None:
        out["client_id"] = data["ClientId"]
    if data.get("ServerSideTokenCheck") is not None:
        out["server_side_token_check"] = data["ServerSideTokenCheck"]
    return out
