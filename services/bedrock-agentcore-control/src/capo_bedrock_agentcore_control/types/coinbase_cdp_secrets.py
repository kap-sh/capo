"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#CoinbaseCdpSecrets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.coinbase_cdp_secret

CoinbaseCdpSecrets: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.coinbase_cdp_secret.CoinbaseCdpSecret"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CoinbaseCdpSecrets) -> list:
    import capo_bedrock_agentcore_control.types.coinbase_cdp_secret

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agentcore_control.types.coinbase_cdp_secret._serialize_json(
                item
            )
        )
    return out
