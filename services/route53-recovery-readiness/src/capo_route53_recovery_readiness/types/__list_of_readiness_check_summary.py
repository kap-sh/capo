"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#__listOfReadinessCheckSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.readiness_check_summary

__listOfReadinessCheckSummary: TypeAlias = list[
    "capo_route53_recovery_readiness.types.readiness_check_summary.ReadinessCheckSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfReadinessCheckSummary:
    import capo_route53_recovery_readiness.types.readiness_check_summary

    out: __listOfReadinessCheckSummary = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53_recovery_readiness.types.readiness_check_summary._deserialize_json(
                item
            )
        )
    return out
