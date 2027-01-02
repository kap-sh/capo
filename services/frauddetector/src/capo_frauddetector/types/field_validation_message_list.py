"""Generated from Smithy shape ``com.amazonaws.frauddetector#fieldValidationMessageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.field_validation_message

fieldValidationMessageList: TypeAlias = list[
    "capo_frauddetector.types.field_validation_message.FieldValidationMessage"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> fieldValidationMessageList:
    import capo_frauddetector.types.field_validation_message

    out: fieldValidationMessageList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_frauddetector.types.field_validation_message._deserialize_aws_json_1_1(
                item
            )
        )
    return out
