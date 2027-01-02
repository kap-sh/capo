"""Generated from Smithy shape ``com.amazonaws.securityagent#BatchDeleteCodeReviewsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.code_review_id_list


class BatchDeleteCodeReviewsInput(TypedDict, closed=True):
    code_review_ids: "capo_securityagent.types.code_review_id_list.CodeReviewIdList"
    """<p>The list of code review identifiers to delete.</p>"""
    agent_space_id: "str"
    """<p>The unique identifier of the agent space that contains the code reviews to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchDeleteCodeReviewsInput) -> dict:
    out: dict = {}
    import capo_securityagent.types.code_review_id_list

    out["codeReviewIds"] = capo_securityagent.types.code_review_id_list._serialize_json(
        value["code_review_ids"]
    )
    out["agentSpaceId"] = value["agent_space_id"]
    return out
