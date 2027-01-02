"""Generated from Smithy shape ``com.amazonaws.omics#WorkflowVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.workflow_version_list_item

WorkflowVersionList: TypeAlias = list[
    "capo_omics.types.workflow_version_list_item.WorkflowVersionListItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WorkflowVersionList:
    import capo_omics.types.workflow_version_list_item

    out: WorkflowVersionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.workflow_version_list_item._deserialize_json(item))
    return out
