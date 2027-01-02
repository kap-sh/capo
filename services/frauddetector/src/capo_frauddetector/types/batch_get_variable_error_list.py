"""Generated from Smithy shape ``com.amazonaws.frauddetector#BatchGetVariableErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.batch_get_variable_error

BatchGetVariableErrorList: TypeAlias = list[
    "capo_frauddetector.types.batch_get_variable_error.BatchGetVariableError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchGetVariableErrorList:
    import capo_frauddetector.types.batch_get_variable_error

    out: BatchGetVariableErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_frauddetector.types.batch_get_variable_error._deserialize_aws_json_1_1(
                item
            )
        )
    return out
