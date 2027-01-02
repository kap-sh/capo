"""Generated from Smithy shape ``com.amazonaws.route53recoverycontrolconfig#__listOfRule``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53_recovery_control_config.types.rule

__listOfRule: TypeAlias = list["capo_route53_recovery_control_config.types.rule.Rule"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfRule:
    import capo_route53_recovery_control_config.types.rule

    out: __listOfRule = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53_recovery_control_config.types.rule._deserialize_json(item)
        )
    return out
