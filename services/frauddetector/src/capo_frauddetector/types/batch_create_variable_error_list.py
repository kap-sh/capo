"""Generated from Smithy shape ``com.amazonaws.frauddetector#BatchCreateVariableErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.batch_create_variable_error

BatchCreateVariableErrorList: TypeAlias = list[
    "capo_frauddetector.types.batch_create_variable_error.BatchCreateVariableError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchCreateVariableErrorList:
    import capo_frauddetector.types.batch_create_variable_error

    out: BatchCreateVariableErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_frauddetector.types.batch_create_variable_error._deserialize_aws_json_1_1(
                item
            )
        )
    return out
