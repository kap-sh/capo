"""Generated from Smithy shape ``com.amazonaws.omics#WorkflowProfileList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.workflow_profile_name

WorkflowProfileList: TypeAlias = list[
    "capo_omics.types.workflow_profile_name.WorkflowProfileName"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WorkflowProfileList:
    return [item for item in data if item is not None]
