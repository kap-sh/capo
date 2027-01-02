"""Generated from Smithy shape ``com.amazonaws.context#GetChangeSetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.agent_context_identifier
    import capo_context.types.change_set_id


class GetChangeSetRequest(TypedDict, closed=True):
    change_set_id: "capo_context.types.change_set_id.ChangeSetId"
    """<p>The change set to fetch, by its opaque instance ID.</p>"""
    agent_context_id: (
        "capo_context.types.agent_context_identifier.AgentContextIdentifier"
    )
    """<p>The agent context that owns the change set, by its ID or ARN.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetChangeSetRequest) -> dict:
    out: dict = {}
    out["changeSetId"] = value["change_set_id"]
    out["agentContextId"] = value["agent_context_id"]
    return out
