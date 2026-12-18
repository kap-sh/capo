"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeAgentPermissionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.agent_id
    import capo_quicksight.types.aws_account_id


class DescribeAgentPermissionsRequest(TypedDict, closed=True):
    agent_id: "capo_quicksight.types.agent_id.AgentId"
    """<p>The unique identifier for the agent.</p>"""
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the agent.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeAgentPermissionsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeAgentPermissionsRequest:
    out: DescribeAgentPermissionsRequest = {}  # type: ignore[typeddict-item]
    if data.get("AgentId") is not None:
        out["agent_id"] = data["AgentId"]
    else:
        out["agent_id"] = ""
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    return out
