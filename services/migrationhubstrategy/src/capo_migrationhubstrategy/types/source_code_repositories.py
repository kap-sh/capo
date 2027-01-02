"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#SourceCodeRepositories``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.source_code_repository

SourceCodeRepositories: TypeAlias = list[
    "capo_migrationhubstrategy.types.source_code_repository.SourceCodeRepository"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SourceCodeRepositories:
    import capo_migrationhubstrategy.types.source_code_repository

    out: SourceCodeRepositories = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migrationhubstrategy.types.source_code_repository._deserialize_json(
                item
            )
        )
    return out
