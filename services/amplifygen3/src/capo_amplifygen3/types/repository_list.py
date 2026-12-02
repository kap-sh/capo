"""Generated from Smithy shape ``com.amazonaws.amplifygen3#RepositoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.repository_summary

RepositoryList: TypeAlias = list[
    "capo_amplifygen3.types.repository_summary.RepositorySummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: RepositoryList) -> list:
    import capo_amplifygen3.types.repository_summary

    out: list = []
    for item in value:
        out.append(capo_amplifygen3.types.repository_summary.serialize_json(item))
    return out


def deserialize_json(data: list) -> RepositoryList:
    import capo_amplifygen3.types.repository_summary

    out: RepositoryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.repository_summary.deserialize_json(item))
    return out
