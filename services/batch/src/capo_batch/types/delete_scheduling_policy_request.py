"""Generated from Smithy shape ``com.amazonaws.batch#DeleteSchedulingPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.string


class DeleteSchedulingPolicyRequest(TypedDict, closed=True):
    arn: NotRequired["capo_batch.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the scheduling policy to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteSchedulingPolicyRequest) -> dict:
    out: dict = {}
    if "arn" in value:
        out["arn"] = value["arn"]
    return out
