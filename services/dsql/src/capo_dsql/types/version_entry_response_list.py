"""Generated from Smithy shape ``com.amazonaws.dsql#VersionEntryResponseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dsql.types.version_entry_response

VersionEntryResponseList: TypeAlias = list[
    "capo_dsql.types.version_entry_response.VersionEntryResponse"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VersionEntryResponseList:
    import capo_dsql.types.version_entry_response

    out: VersionEntryResponseList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dsql.types.version_entry_response._deserialize_json(item))
    return out
