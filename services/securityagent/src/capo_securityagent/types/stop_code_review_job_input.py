"""Generated from Smithy shape ``com.amazonaws.securityagent#StopCodeReviewJobInput``."""

from typing_extensions import TypedDict


class StopCodeReviewJobInput(TypedDict, closed=True):
    agent_space_id: "str"
    """<p>The unique identifier of the agent space.</p>"""
    code_review_job_id: "str"
    """<p>The unique identifier of the code review job to stop.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StopCodeReviewJobInput) -> dict:
    out: dict = {}
    out["agentSpaceId"] = value["agent_space_id"]
    out["codeReviewJobId"] = value["code_review_job_id"]
    return out
