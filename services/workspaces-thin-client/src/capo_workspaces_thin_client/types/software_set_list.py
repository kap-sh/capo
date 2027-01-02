"""Generated from Smithy shape ``com.amazonaws.workspacesthinclient#SoftwareSetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_thin_client.types.software_set_summary

SoftwareSetList: TypeAlias = list[
    "capo_workspaces_thin_client.types.software_set_summary.SoftwareSetSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SoftwareSetList:
    import capo_workspaces_thin_client.types.software_set_summary

    out: SoftwareSetList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces_thin_client.types.software_set_summary._deserialize_json(
                item
            )
        )
    return out
