"""Generated from Smithy shape ``com.amazonaws.route53recoverycontrolconfig#ListSafetyRulesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_control_config.types.__list_of_rule
    import capo_route53_recovery_control_config.types.__string_min1_max8096_pattern_s


class ListSafetyRulesResponse(TypedDict, closed=True):
    next_token: NotRequired[
        "capo_route53_recovery_control_config.types.__string_min1_max8096_pattern_s.__stringMin1Max8096PatternS"
    ]
    """<p>The token that identifies which batch of results you want to see.</p>"""
    safety_rules: NotRequired[
        "capo_route53_recovery_control_config.types.__list_of_rule.__listOfRule"
    ]
    """<p>The list of safety rules in a control panel.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSafetyRulesResponse:
    out: ListSafetyRulesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("SafetyRules") is not None:
        import capo_route53_recovery_control_config.types.__list_of_rule

        out["safety_rules"] = (
            capo_route53_recovery_control_config.types.__list_of_rule._deserialize_json(
                data["SafetyRules"]
            )
        )
    return out
