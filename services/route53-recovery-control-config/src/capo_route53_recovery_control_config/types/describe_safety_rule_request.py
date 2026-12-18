"""Generated from Smithy shape ``com.amazonaws.route53recoverycontrolconfig#DescribeSafetyRuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_control_config.types.__string


class DescribeSafetyRuleRequest(TypedDict, closed=True):
    safety_rule_arn: "capo_route53_recovery_control_config.types.__string.__string"
    """<p>The ARN of the safety rule.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeSafetyRuleRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeSafetyRuleRequest:
    out: DescribeSafetyRuleRequest = {}  # type: ignore[typeddict-item]
    if data.get("SafetyRuleArn") is not None:
        out["safety_rule_arn"] = data["SafetyRuleArn"]
    else:
        out["safety_rule_arn"] = ""
    return out
