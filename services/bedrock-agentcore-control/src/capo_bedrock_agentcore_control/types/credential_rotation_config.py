"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#CredentialRotationConfig``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    SerializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.coinbase_cdp_rotation_targets


class CredentialRotationConfigCoinbaseCDPMember(TypedDict, closed=True):
    coinbaseCDP: "capo_bedrock_agentcore_control.types.coinbase_cdp_rotation_targets.CoinbaseCdpRotationTargets"


CredentialRotationConfig: TypeAlias = (
    CredentialRotationConfigCoinbaseCDPMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: CredentialRotationConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CredentialRotationConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "coinbaseCDP" in value:
        import capo_bedrock_agentcore_control.types.coinbase_cdp_rotation_targets

        return {
            "coinbaseCDP": capo_bedrock_agentcore_control.types.coinbase_cdp_rotation_targets._serialize_json(
                value["coinbaseCDP"]
            )
        }
    else:
        raise SerializationError("CredentialRotationConfig: no variant present")
