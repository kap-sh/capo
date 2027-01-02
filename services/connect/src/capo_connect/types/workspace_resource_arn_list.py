"""Generated from Smithy shape ``com.amazonaws.connect#WorkspaceResourceArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.arn

WorkspaceResourceArnList: TypeAlias = list["capo_connect.types.arn.ARN"]


# --- restJson1 ser/de ---
def _serialize_json(value: WorkspaceResourceArnList) -> list:
    return list(value)
