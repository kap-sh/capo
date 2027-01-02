"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#__listOfResourceSetOutput``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.resource_set_output

__listOfResourceSetOutput: TypeAlias = list[
    "capo_route53_recovery_readiness.types.resource_set_output.ResourceSetOutput"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfResourceSetOutput:
    import capo_route53_recovery_readiness.types.resource_set_output

    out: __listOfResourceSetOutput = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53_recovery_readiness.types.resource_set_output._deserialize_json(
                item
            )
        )
    return out
