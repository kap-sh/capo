"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#GetTokenVaultRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.token_vault_id_type


class GetTokenVaultRequest(TypedDict, closed=True):
    token_vault_id: NotRequired[
        "capo_bedrock_agentcore_control.types.token_vault_id_type.TokenVaultIdType"
    ]
    """<p>The unique identifier of the token vault to retrieve.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetTokenVaultRequest) -> dict:
    out: dict = {}
    if "token_vault_id" in value:
        out["tokenVaultId"] = value["token_vault_id"]
    return out
