"""Generated from Smithy shape ``com.amazonaws.quicksight#MemberIdArnPair``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.restrictive_resource_id


class MemberIdArnPair(TypedDict, closed=True):
    member_id: NotRequired[
        "capo_quicksight.types.restrictive_resource_id.RestrictiveResourceId"
    ]
    """<p>The ID of the member.</p>"""
    member_arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the member.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MemberIdArnPair:
    out: MemberIdArnPair = {}  # type: ignore[typeddict-item]
    if data.get("MemberId") is not None:
        out["member_id"] = data["MemberId"]
    if data.get("MemberArn") is not None:
        out["member_arn"] = data["MemberArn"]
    return out
