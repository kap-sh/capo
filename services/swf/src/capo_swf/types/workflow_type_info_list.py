"""Generated from Smithy shape ``com.amazonaws.swf#WorkflowTypeInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_swf.types.workflow_type_info

WorkflowTypeInfoList: TypeAlias = list[
    "capo_swf.types.workflow_type_info.WorkflowTypeInfo"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> WorkflowTypeInfoList:
    import capo_swf.types.workflow_type_info

    out: WorkflowTypeInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_swf.types.workflow_type_info._deserialize_aws_json_1_0(item))
    return out
