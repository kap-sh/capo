"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#GetPolicyEngineRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.resource_id


class GetPolicyEngineRequest(TypedDict, closed=True):
    policy_engine_id: "capo_bedrock_agentcore_control.types.resource_id.ResourceId"
    """<p>The unique identifier of the policy engine to be retrieved. This must be a valid policy engine ID that exists within the account.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetPolicyEngineRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetPolicyEngineRequest:
    out: GetPolicyEngineRequest = {}  # type: ignore[typeddict-item]
    if data.get("policyEngineId") is not None:
        out["policy_engine_id"] = data["policyEngineId"]
    else:
        out["policy_engine_id"] = ""
    return out
