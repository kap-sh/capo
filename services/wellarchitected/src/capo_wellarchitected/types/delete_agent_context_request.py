"""Generated from Smithy shape ``com.amazonaws.wellarchitected#DeleteAgentContextRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.agent_profile_arn
    import capo_wellarchitected.types.uuid


class DeleteAgentContextRequest(TypedDict, closed=True):
    profile_arn: "capo_wellarchitected.types.agent_profile_arn.AgentProfileArn"
    """<p>The Amazon Resource Name (ARN) of the profile containing the context.</p>"""
    id: "capo_wellarchitected.types.uuid.UUID"
    """<p>The unique identifier of the context to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteAgentContextRequest) -> dict:
    out: dict = {}
    return out
