"""Generated from Smithy shape ``com.amazonaws.workspacesweb#ArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_web.types.arn

ArnList: TypeAlias = list["capo_workspaces_web.types.arn.ARN"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ArnList:
    return [item for item in data if item is not None]
