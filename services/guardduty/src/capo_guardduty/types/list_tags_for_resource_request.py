"""Generated from Smithy shape ``com.amazonaws.guardduty#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.guard_duty_arn


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_guardduty.types.guard_duty_arn.GuardDutyArn"
    """<p>The Amazon Resource Name (ARN) for the given GuardDuty resource. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    return out
