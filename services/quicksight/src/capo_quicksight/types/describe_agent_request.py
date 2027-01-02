"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeAgentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.agent_id
    import capo_quicksight.types.aws_account_id


class DescribeAgentRequest(TypedDict, closed=True):
    agent_id: "capo_quicksight.types.agent_id.AgentId"
    """<p>The unique identifier for the agent.</p>"""
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the agent.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeAgentRequest) -> dict:
    out: dict = {}
    return out
