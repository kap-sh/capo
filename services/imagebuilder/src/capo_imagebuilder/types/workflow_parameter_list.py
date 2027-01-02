"""Generated from Smithy shape ``com.amazonaws.imagebuilder#WorkflowParameterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.workflow_parameter

WorkflowParameterList: TypeAlias = list[
    "capo_imagebuilder.types.workflow_parameter.WorkflowParameter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: WorkflowParameterList) -> list:
    import capo_imagebuilder.types.workflow_parameter

    out: list = []
    for item in value:
        out.append(capo_imagebuilder.types.workflow_parameter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> WorkflowParameterList:
    import capo_imagebuilder.types.workflow_parameter

    out: WorkflowParameterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_imagebuilder.types.workflow_parameter._deserialize_json(item))
    return out
