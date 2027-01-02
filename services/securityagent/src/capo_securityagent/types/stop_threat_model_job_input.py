"""Generated from Smithy shape ``com.amazonaws.securityagent#StopThreatModelJobInput``."""

from typing_extensions import TypedDict


class StopThreatModelJobInput(TypedDict, closed=True):
    agent_space_id: "str"
    """<p>The unique identifier of the agent space.</p>"""
    threat_model_job_id: "str"
    """<p>The unique identifier of the threat model job to stop.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StopThreatModelJobInput) -> dict:
    out: dict = {}
    out["agentSpaceId"] = value["agent_space_id"]
    out["threatModelJobId"] = value["threat_model_job_id"]
    return out
