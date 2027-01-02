"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#__listOfResourceResult``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.resource_result

__listOfResourceResult: TypeAlias = list[
    "capo_route53_recovery_readiness.types.resource_result.ResourceResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfResourceResult:
    import capo_route53_recovery_readiness.types.resource_result

    out: __listOfResourceResult = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53_recovery_readiness.types.resource_result._deserialize_json(
                item
            )
        )
    return out
