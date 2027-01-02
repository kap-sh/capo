"""Generated from Smithy shape ``com.amazonaws.amplifygen3#RepositoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.repository_summary

RepositoryList: TypeAlias = list[
    "capo_amplifygen3.types.repository_summary.RepositorySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RepositoryList:
    import capo_amplifygen3.types.repository_summary

    out: RepositoryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.repository_summary._deserialize_json(item))
    return out
