"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#__listOfReadinessCheckOutput``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.readiness_check_output

__listOfReadinessCheckOutput: TypeAlias = list[
    "capo_route53_recovery_readiness.types.readiness_check_output.ReadinessCheckOutput"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfReadinessCheckOutput:
    import capo_route53_recovery_readiness.types.readiness_check_output

    out: __listOfReadinessCheckOutput = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53_recovery_readiness.types.readiness_check_output._deserialize_json(
                item
            )
        )
    return out
