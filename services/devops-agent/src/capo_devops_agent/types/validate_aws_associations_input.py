"""Generated from Smithy shape ``com.amazonaws.devopsagent#ValidateAwsAssociationsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.agent_space_id


class ValidateAwsAssociationsInput(TypedDict, closed=True):
    agent_space_id: "capo_devops_agent.types.agent_space_id.AgentSpaceId"
    """<p>The unique identifier of the AgentSpace</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ValidateAwsAssociationsInput) -> dict:
    out: dict = {}
    return out
