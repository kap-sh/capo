"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ListOauth2CredentialProvidersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.oauth2_credential_providers


class ListOauth2CredentialProvidersResponse(TypedDict, closed=True):
    credential_providers: "capo_bedrock_agentcore_control.types.oauth2_credential_providers.Oauth2CredentialProviders"
    """<p>The list of OAuth2 credential providers.</p>"""
    next_token: NotRequired["str"]
    """<p>Pagination token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListOauth2CredentialProvidersResponse:
    out: ListOauth2CredentialProvidersResponse = {}  # type: ignore[typeddict-item]
    if data.get("credentialProviders") is not None:
        import capo_bedrock_agentcore_control.types.oauth2_credential_providers

        out["credential_providers"] = (
            capo_bedrock_agentcore_control.types.oauth2_credential_providers._deserialize_json(
                data["credentialProviders"]
            )
        )
    else:
        out["credential_providers"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
