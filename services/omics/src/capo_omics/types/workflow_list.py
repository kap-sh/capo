"""Generated from Smithy shape ``com.amazonaws.omics#WorkflowList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.workflow_list_item

WorkflowList: TypeAlias = list["capo_omics.types.workflow_list_item.WorkflowListItem"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WorkflowList:
    import capo_omics.types.workflow_list_item

    out: WorkflowList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.workflow_list_item._deserialize_json(item))
    return out
