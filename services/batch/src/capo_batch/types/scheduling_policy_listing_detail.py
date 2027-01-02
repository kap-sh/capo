"""Generated from Smithy shape ``com.amazonaws.batch#SchedulingPolicyListingDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.string


class SchedulingPolicyListingDetail(TypedDict, closed=True):
    arn: NotRequired["capo_batch.types.string.String"]
    """<p>Amazon Resource Name (ARN) of the scheduling policy.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SchedulingPolicyListingDetail:
    out: SchedulingPolicyListingDetail = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    return out
