"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#SetTokenVaultCMKRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.kms_configuration
    import capo_bedrock_agentcore_control.types.token_vault_id_type


class SetTokenVaultCMKRequest(TypedDict, closed=True):
    token_vault_id: NotRequired[
        "capo_bedrock_agentcore_control.types.token_vault_id_type.TokenVaultIdType"
    ]
    """<p>The unique identifier of the token vault to update.</p>"""
    kms_configuration: (
        "capo_bedrock_agentcore_control.types.kms_configuration.KmsConfiguration"
    )
    """<p>The KMS configuration for the token vault, including the key type and KMS key ARN.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SetTokenVaultCMKRequest) -> dict:
    out: dict = {}
    if "token_vault_id" in value:
        out["tokenVaultId"] = value["token_vault_id"]
    import capo_bedrock_agentcore_control.types.kms_configuration

    out["kmsConfiguration"] = (
        capo_bedrock_agentcore_control.types.kms_configuration._serialize_json(
            value["kms_configuration"]
        )
    )
    return out
