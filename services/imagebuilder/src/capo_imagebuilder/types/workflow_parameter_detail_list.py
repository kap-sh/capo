"""Generated from Smithy shape ``com.amazonaws.imagebuilder#WorkflowParameterDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.workflow_parameter_detail

WorkflowParameterDetailList: TypeAlias = list[
    "capo_imagebuilder.types.workflow_parameter_detail.WorkflowParameterDetail"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> WorkflowParameterDetailList:
    import capo_imagebuilder.types.workflow_parameter_detail

    out: WorkflowParameterDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_imagebuilder.types.workflow_parameter_detail.deserialize_json(item)
        )
    return out
