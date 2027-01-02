"""Generated from Smithy shape ``com.amazonaws.devopsagent#AgentSpaceServiceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.role_arn


class AgentSpaceServiceDetails(TypedDict, closed=True):
    assumable_role_arn: "capo_devops_agent.types.role_arn.RoleArn"
    """<p>The Amazon Resource Name (ARN) of the IAM role that AWS Ops Agent assumes as this AgentSpace's identity when it calls linked AgentSpaces.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AgentSpaceServiceDetails) -> dict:
    out: dict = {}
    out["assumableRoleArn"] = value["assumable_role_arn"]
    return out
