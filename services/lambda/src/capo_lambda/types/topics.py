"""Generated from Smithy shape ``com.amazonaws.lambda#Topics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lambda.types.topic

Topics: TypeAlias = list["capo_lambda.types.topic.Topic"]


# --- restJson1 ser/de ---
def _serialize_json(value: Topics) -> list:
    return list(value)


def _deserialize_json(data: list) -> Topics:
    return [item for item in data if item is not None]
