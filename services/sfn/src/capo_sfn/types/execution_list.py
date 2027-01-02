"""Generated from Smithy shape ``com.amazonaws.sfn#ExecutionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sfn.types.execution_list_item

ExecutionList: TypeAlias = list["capo_sfn.types.execution_list_item.ExecutionListItem"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ExecutionList:
    import capo_sfn.types.execution_list_item

    out: ExecutionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sfn.types.execution_list_item._deserialize_aws_json_1_0(item))
    return out
