"""Generated from Smithy shape ``com.amazonaws.omics#VersionDeleteErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.version_delete_error

VersionDeleteErrorList: TypeAlias = list[
    "capo_omics.types.version_delete_error.VersionDeleteError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VersionDeleteErrorList:
    import capo_omics.types.version_delete_error

    out: VersionDeleteErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.version_delete_error._deserialize_json(item))
    return out
