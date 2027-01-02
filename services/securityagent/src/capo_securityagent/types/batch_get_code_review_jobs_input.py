"""Generated from Smithy shape ``com.amazonaws.securityagent#BatchGetCodeReviewJobsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.code_review_job_id_list


class BatchGetCodeReviewJobsInput(TypedDict, closed=True):
    code_review_job_ids: (
        "capo_securityagent.types.code_review_job_id_list.CodeReviewJobIdList"
    )
    """<p>The list of code review job identifiers to retrieve.</p>"""
    agent_space_id: "str"
    """<p>The unique identifier of the agent space that contains the code review jobs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetCodeReviewJobsInput) -> dict:
    out: dict = {}
    import capo_securityagent.types.code_review_job_id_list

    out["codeReviewJobIds"] = (
        capo_securityagent.types.code_review_job_id_list._serialize_json(
            value["code_review_job_ids"]
        )
    )
    out["agentSpaceId"] = value["agent_space_id"]
    return out
