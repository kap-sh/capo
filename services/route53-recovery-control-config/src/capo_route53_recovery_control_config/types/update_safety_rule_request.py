"""Generated from Smithy shape ``com.amazonaws.route53recoverycontrolconfig#UpdateSafetyRuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_control_config.types.assertion_rule_update
    import capo_route53_recovery_control_config.types.gating_rule_update


class UpdateSafetyRuleRequest(TypedDict, closed=True):
    assertion_rule_update: NotRequired[
        "capo_route53_recovery_control_config.types.assertion_rule_update.AssertionRuleUpdate"
    ]
    """<p>The assertion rule to update.</p>"""
    gating_rule_update: NotRequired[
        "capo_route53_recovery_control_config.types.gating_rule_update.GatingRuleUpdate"
    ]
    """<p>The gating rule to update.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateSafetyRuleRequest) -> dict:
    out: dict = {}
    if "assertion_rule_update" in value:
        import capo_route53_recovery_control_config.types.assertion_rule_update

        out["AssertionRuleUpdate"] = (
            capo_route53_recovery_control_config.types.assertion_rule_update._serialize_json(
                value["assertion_rule_update"]
            )
        )
    if "gating_rule_update" in value:
        import capo_route53_recovery_control_config.types.gating_rule_update

        out["GatingRuleUpdate"] = (
            capo_route53_recovery_control_config.types.gating_rule_update._serialize_json(
                value["gating_rule_update"]
            )
        )
    return out
