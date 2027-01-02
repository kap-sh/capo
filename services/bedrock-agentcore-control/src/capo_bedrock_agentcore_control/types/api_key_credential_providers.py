"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ApiKeyCredentialProviders``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.api_key_credential_provider_item

ApiKeyCredentialProviders: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.api_key_credential_provider_item.ApiKeyCredentialProviderItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ApiKeyCredentialProviders:
    import capo_bedrock_agentcore_control.types.api_key_credential_provider_item

    out: ApiKeyCredentialProviders = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore_control.types.api_key_credential_provider_item._deserialize_json(
                item
            )
        )
    return out
