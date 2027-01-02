"""Generated from Smithy shape ``com.amazonaws.securityhub#CreateAutomationRuleV2Response``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class CreateAutomationRuleV2Response(TypedDict, closed=True):
    rule_arn: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The ARN of the V2 automation rule.</p>"""
    rule_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The ID of the V2 automation rule.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateAutomationRuleV2Response:
    out: CreateAutomationRuleV2Response = {}  # type: ignore[typeddict-item]
    if data.get("RuleArn") is not None:
        out["rule_arn"] = data["RuleArn"]
    if data.get("RuleId") is not None:
        out["rule_id"] = data["RuleId"]
    return out
