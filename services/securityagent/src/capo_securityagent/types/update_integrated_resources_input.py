"""Generated from Smithy shape ``com.amazonaws.securityagent#UpdateIntegratedResourcesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.agent_space_id
    import capo_securityagent.types.integrated_resource_input_item_list
    import capo_securityagent.types.integration_id


class UpdateIntegratedResourcesInput(TypedDict, closed=True):
    agent_space_id: "capo_securityagent.types.agent_space_id.AgentSpaceId"
    """<p>The unique identifier of the agent space.</p>"""
    integration_id: "capo_securityagent.types.integration_id.IntegrationId"
    """<p>The unique identifier of the integration.</p>"""
    items: "capo_securityagent.types.integrated_resource_input_item_list.IntegratedResourceInputItemList"
    """<p>The list of integrated resource items to update.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateIntegratedResourcesInput) -> dict:
    out: dict = {}
    out["agentSpaceId"] = value["agent_space_id"]
    out["integrationId"] = value["integration_id"]
    import capo_securityagent.types.integrated_resource_input_item_list

    out["items"] = (
        capo_securityagent.types.integrated_resource_input_item_list._serialize_json(
            value["items"]
        )
    )
    return out
