"""Generated from Smithy shape ``com.amazonaws.imagebuilder#WorkflowVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.workflow_version

WorkflowVersionList: TypeAlias = list[
    "capo_imagebuilder.types.workflow_version.WorkflowVersion"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WorkflowVersionList:
    import capo_imagebuilder.types.workflow_version

    out: WorkflowVersionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_imagebuilder.types.workflow_version._deserialize_json(item))
    return out
