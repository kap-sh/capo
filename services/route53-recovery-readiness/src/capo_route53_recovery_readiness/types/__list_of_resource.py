"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#__listOfResource``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.resource

__listOfResource: TypeAlias = list[
    "capo_route53_recovery_readiness.types.resource.Resource"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfResource) -> list:
    import capo_route53_recovery_readiness.types.resource

    out: list = []
    for item in value:
        out.append(capo_route53_recovery_readiness.types.resource._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfResource:
    import capo_route53_recovery_readiness.types.resource

    out: __listOfResource = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53_recovery_readiness.types.resource._deserialize_json(item)
        )
    return out
