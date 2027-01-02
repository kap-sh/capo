"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#__listOfMessage``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.message

__listOfMessage: TypeAlias = list[
    "capo_route53_recovery_readiness.types.message.Message"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfMessage:
    import capo_route53_recovery_readiness.types.message

    out: __listOfMessage = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53_recovery_readiness.types.message._deserialize_json(item)
        )
    return out
