"""Generated from Smithy shape ``com.amazonaws.securityagent#StartThreatModelJobInput``."""

from typing_extensions import TypedDict


class StartThreatModelJobInput(TypedDict, closed=True):
    agent_space_id: "str"
    """<p>The unique identifier of the agent space.</p>"""
    threat_model_id: "str"
    """<p>The unique identifier of the threat model to start a job for.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartThreatModelJobInput) -> dict:
    out: dict = {}
    out["agentSpaceId"] = value["agent_space_id"]
    out["threatModelId"] = value["threat_model_id"]
    return out
