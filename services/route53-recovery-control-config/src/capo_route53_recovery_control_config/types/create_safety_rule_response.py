"""Generated from Smithy shape ``com.amazonaws.route53recoverycontrolconfig#CreateSafetyRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_control_config.types.assertion_rule
    import capo_route53_recovery_control_config.types.gating_rule


class CreateSafetyRuleResponse(TypedDict, closed=True):
    assertion_rule: NotRequired[
        "capo_route53_recovery_control_config.types.assertion_rule.AssertionRule"
    ]
    """<p>The assertion rule created.</p>"""
    gating_rule: NotRequired[
        "capo_route53_recovery_control_config.types.gating_rule.GatingRule"
    ]
    """<p>The gating rule created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateSafetyRuleResponse:
    out: CreateSafetyRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("AssertionRule") is not None:
        import capo_route53_recovery_control_config.types.assertion_rule

        out["assertion_rule"] = (
            capo_route53_recovery_control_config.types.assertion_rule._deserialize_json(
                data["AssertionRule"]
            )
        )
    if data.get("GatingRule") is not None:
        import capo_route53_recovery_control_config.types.gating_rule

        out["gating_rule"] = (
            capo_route53_recovery_control_config.types.gating_rule._deserialize_json(
                data["GatingRule"]
            )
        )
    return out
