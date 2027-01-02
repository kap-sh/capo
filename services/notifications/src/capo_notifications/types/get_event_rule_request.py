"""Generated from Smithy shape ``com.amazonaws.notifications#GetEventRuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_notifications.types.event_rule_arn


class GetEventRuleRequest(TypedDict, closed=True):
    arn: "capo_notifications.types.event_rule_arn.EventRuleArn"
    """<p>The Amazon Resource Name (ARN) of the <code>EventRule</code> to return.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetEventRuleRequest) -> dict:
    out: dict = {}
    return out
