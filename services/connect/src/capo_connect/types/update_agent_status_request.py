"""Generated from Smithy shape ``com.amazonaws.connect#UpdateAgentStatusRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.agent_status_id
    import capo_connect.types.agent_status_name
    import capo_connect.types.agent_status_order_number
    import capo_connect.types.agent_status_state
    import capo_connect.types.boolean
    import capo_connect.types.instance_id
    import capo_connect.types.update_agent_status_description


class UpdateAgentStatusRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    agent_status_id: "capo_connect.types.agent_status_id.AgentStatusId"
    """<p>The identifier of the agent status.</p>"""
    name: NotRequired["capo_connect.types.agent_status_name.AgentStatusName"]
    """<p>The name of the agent status.</p>"""
    description: NotRequired[
        "capo_connect.types.update_agent_status_description.UpdateAgentStatusDescription"
    ]
    """<p>The description of the agent status.</p>"""
    state: NotRequired["capo_connect.types.agent_status_state.AgentStatusState"]
    """<p>The state of the agent status.</p>"""
    display_order: NotRequired[
        "capo_connect.types.agent_status_order_number.AgentStatusOrderNumber"
    ]
    """<p>The display order of the agent status.</p>"""
    reset_order_number: NotRequired["capo_connect.types.boolean.Boolean"]
    """<p>A number indicating the reset order of the agent status.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateAgentStatusRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "state" in value:
        import capo_connect.types.agent_status_state

        out["State"] = capo_connect.types.agent_status_state._serialize_json(
            value["state"]
        )
    if "display_order" in value:
        out["DisplayOrder"] = value["display_order"]
    if "reset_order_number" in value:
        out["ResetOrderNumber"] = value["reset_order_number"]
    return out
