"""Generated from Smithy shape ``com.amazonaws.imagebuilder#WorkflowConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.workflow_configuration

WorkflowConfigurationList: TypeAlias = list[
    "capo_imagebuilder.types.workflow_configuration.WorkflowConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: WorkflowConfigurationList) -> list:
    import capo_imagebuilder.types.workflow_configuration

    out: list = []
    for item in value:
        out.append(capo_imagebuilder.types.workflow_configuration._serialize_json(item))
    return out


def _deserialize_json(data: list) -> WorkflowConfigurationList:
    import capo_imagebuilder.types.workflow_configuration

    out: WorkflowConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_imagebuilder.types.workflow_configuration._deserialize_json(item)
        )
    return out
