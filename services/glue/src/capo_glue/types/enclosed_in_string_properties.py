"""Generated from Smithy shape ``com.amazonaws.glue#EnclosedInStringProperties``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.enclosed_in_string_property

EnclosedInStringProperties: TypeAlias = list[
    "capo_glue.types.enclosed_in_string_property.EnclosedInStringProperty"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EnclosedInStringProperties) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> EnclosedInStringProperties:
    return [item for item in data if item is not None]
