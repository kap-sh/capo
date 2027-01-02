"""Generated from Smithy shape ``com.amazonaws.securityagent#StartCodeReviewJobInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.diff_source


class StartCodeReviewJobInput(TypedDict, closed=True):
    agent_space_id: "str"
    """<p>The unique identifier of the agent space.</p>"""
    code_review_id: "str"
    """<p>The unique identifier of the code review to start a job for.</p>"""
    diff_source: NotRequired["capo_securityagent.types.diff_source.DiffSource"]
    """<p>Source of the diff for a differential scan. When present, the job analyzes only the changed lines instead of performing a full scan.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartCodeReviewJobInput) -> dict:
    out: dict = {}
    out["agentSpaceId"] = value["agent_space_id"]
    out["codeReviewId"] = value["code_review_id"]
    if "diff_source" in value:
        import capo_securityagent.types.diff_source

        out["diffSource"] = capo_securityagent.types.diff_source._serialize_json(
            value["diff_source"]
        )
    return out
