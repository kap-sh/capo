"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PaymentCredentialProviders``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.payment_credential_provider_item

PaymentCredentialProviders: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.payment_credential_provider_item.PaymentCredentialProviderItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PaymentCredentialProviders:
    import capo_bedrock_agentcore_control.types.payment_credential_provider_item

    out: PaymentCredentialProviders = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore_control.types.payment_credential_provider_item._deserialize_json(
                item
            )
        )
    return out
