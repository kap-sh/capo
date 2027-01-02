"""Generated from Smithy shape ``com.amazonaws.workdocs#GroupMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workdocs.types.group_metadata

GroupMetadataList: TypeAlias = list["capo_workdocs.types.group_metadata.GroupMetadata"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GroupMetadataList:
    import capo_workdocs.types.group_metadata

    out: GroupMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workdocs.types.group_metadata._deserialize_json(item))
    return out
