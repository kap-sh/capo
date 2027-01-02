"""Generated from Smithy shape ``com.amazonaws.mturk#GetAssignmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.assignment
    import capo_mturk.types.hit


class GetAssignmentResponse(TypedDict, closed=True):
    assignment: NotRequired["capo_mturk.types.assignment.Assignment"]
    """<p> The assignment. The response includes one Assignment element. </p>"""
    hit: NotRequired["capo_mturk.types.hit.HIT"]
    """<p> The HIT associated with this assignment. The response includes one HIT element.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetAssignmentResponse:
    out: GetAssignmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("Assignment") is not None:
        import capo_mturk.types.assignment

        out["assignment"] = capo_mturk.types.assignment._deserialize_aws_json_1_1(
            data["Assignment"]
        )
    if data.get("HIT") is not None:
        import capo_mturk.types.hit

        out["hit"] = capo_mturk.types.hit._deserialize_aws_json_1_1(data["HIT"])
    return out
