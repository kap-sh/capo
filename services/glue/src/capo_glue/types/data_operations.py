"""Generated from Smithy shape ``com.amazonaws.glue#DataOperations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.data_operation

DataOperations: TypeAlias = list["capo_glue.types.data_operation.DataOperation"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DataOperations:
    import capo_glue.types.data_operation

    out: DataOperations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.data_operation._deserialize_aws_json_1_1(item))
    return out
