"""Generated from Smithy shape ``com.amazonaws.workspacesthinclient#SoftwareList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_thin_client.types.software

SoftwareList: TypeAlias = list["capo_workspaces_thin_client.types.software.Software"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SoftwareList:
    import capo_workspaces_thin_client.types.software

    out: SoftwareList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces_thin_client.types.software._deserialize_json(item))
    return out
