"""Generated from Smithy shape ``com.amazonaws.lightsail#AccessReceiverList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.resource_receiving_access

AccessReceiverList: TypeAlias = list[
    "capo_lightsail.types.resource_receiving_access.ResourceReceivingAccess"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AccessReceiverList:
    import capo_lightsail.types.resource_receiving_access

    out: AccessReceiverList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.resource_receiving_access._deserialize_aws_json_1_1(
                item
            )
        )
    return out
