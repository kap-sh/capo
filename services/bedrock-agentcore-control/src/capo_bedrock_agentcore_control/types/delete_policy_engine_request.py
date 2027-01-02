"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#DeletePolicyEngineRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.resource_id


class DeletePolicyEngineRequest(TypedDict, closed=True):
    policy_engine_id: "capo_bedrock_agentcore_control.types.resource_id.ResourceId"
    """<p>The unique identifier of the policy engine to be deleted. This must be a valid policy engine ID that exists within the account.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeletePolicyEngineRequest) -> dict:
    out: dict = {}
    return out
