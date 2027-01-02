"""Generated from Smithy shape ``com.amazonaws.signin#CreateOAuth2TokenWithIAMRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_signin.types.client_credentials_grant_type
    import capo_signin.types.resource


class CreateOAuth2TokenWithIAMRequest(TypedDict, closed=True):
    grant_type: (
        "capo_signin.types.client_credentials_grant_type.ClientCredentialsGrantType"
    )
    """The OAuth 2.0 grant type. Must be "client_credentials"."""
    resource: "capo_signin.types.resource.Resource"
    """The OAuth resource for which the access token is requested. Example: "aws-mcp.amazonaws.com"."""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateOAuth2TokenWithIAMRequest) -> dict:
    out: dict = {}
    out["grant_type"] = value["grant_type"]
    out["resource"] = value["resource"]
    return out
