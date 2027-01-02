"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#SynchronizeGatewayTargetsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.gateway_identifier
    import capo_bedrock_agentcore_control.types.target_id_list


class SynchronizeGatewayTargetsRequest(TypedDict, closed=True):
    gateway_identifier: (
        "capo_bedrock_agentcore_control.types.gateway_identifier.GatewayIdentifier"
    )
    """<p>The gateway Identifier.</p>"""
    target_id_list: "capo_bedrock_agentcore_control.types.target_id_list.TargetIdList"
    """<p>The target ID list.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SynchronizeGatewayTargetsRequest) -> dict:
    out: dict = {}
    import capo_bedrock_agentcore_control.types.target_id_list

    out["targetIdList"] = (
        capo_bedrock_agentcore_control.types.target_id_list._serialize_json(
            value["target_id_list"]
        )
    )
    return out
