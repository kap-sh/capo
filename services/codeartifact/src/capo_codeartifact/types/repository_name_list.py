"""Generated from Smithy shape ``com.amazonaws.codeartifact#RepositoryNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeartifact.types.repository_name

RepositoryNameList: TypeAlias = list[
    "capo_codeartifact.types.repository_name.RepositoryName"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RepositoryNameList:
    return [item for item in data if item is not None]
