"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsWafRuleGroupRulesActionDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsWafRuleGroupRulesActionDetails(TypedDict, closed=True):
    type: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The action that WAF should take on a web request when it matches the rule's statement.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsWafRuleGroupRulesActionDetails) -> dict:
    out: dict = {}
    if "type" in value:
        out["Type"] = value["type"]
    return out


def _deserialize_json(data: dict) -> AwsWafRuleGroupRulesActionDetails:
    out: AwsWafRuleGroupRulesActionDetails = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    return out
