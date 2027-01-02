"""Generated from Smithy shape ``com.amazonaws.devicefarm#IncompatibilityMessages``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.incompatibility_message

IncompatibilityMessages: TypeAlias = list[
    "capo_device_farm.types.incompatibility_message.IncompatibilityMessage"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> IncompatibilityMessages:
    import capo_device_farm.types.incompatibility_message

    out: IncompatibilityMessages = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_device_farm.types.incompatibility_message._deserialize_aws_json_1_1(
                item
            )
        )
    return out
