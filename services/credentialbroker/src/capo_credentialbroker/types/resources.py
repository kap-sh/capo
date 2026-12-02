"""Generated from Smithy shape ``com.amazonaws.credentialbroker#Resources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_credentialbroker.types.resource_value

Resources: TypeAlias = list["capo_credentialbroker.types.resource_value.ResourceValue"]


# --- restJson1 ser/de ---
def serialize_json(value: Resources) -> list:
    return list(value)


def deserialize_json(data: list) -> Resources:
    return [item for item in data if item is not None]
