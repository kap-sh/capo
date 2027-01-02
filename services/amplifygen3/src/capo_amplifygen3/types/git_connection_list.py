"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GitConnectionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.git_connection_summary

GitConnectionList: TypeAlias = list[
    "capo_amplifygen3.types.git_connection_summary.GitConnectionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GitConnectionList:
    import capo_amplifygen3.types.git_connection_summary

    out: GitConnectionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_amplifygen3.types.git_connection_summary._deserialize_json(item)
        )
    return out
