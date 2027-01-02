"""Generated from Smithy shape ``com.amazonaws.securityagent#SourceCodeRepositoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.source_code_repository

SourceCodeRepositoryList: TypeAlias = list[
    "capo_securityagent.types.source_code_repository.SourceCodeRepository"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SourceCodeRepositoryList) -> list:
    import capo_securityagent.types.source_code_repository

    out: list = []
    for item in value:
        out.append(
            capo_securityagent.types.source_code_repository._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> SourceCodeRepositoryList:
    import capo_securityagent.types.source_code_repository

    out: SourceCodeRepositoryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityagent.types.source_code_repository._deserialize_json(item)
        )
    return out
