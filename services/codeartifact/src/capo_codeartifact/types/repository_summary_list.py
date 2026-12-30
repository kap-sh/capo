"""Generated from Smithy shape ``com.amazonaws.codeartifact#RepositorySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeartifact.types.repository_summary

RepositorySummaryList: TypeAlias = list[
    "capo_codeartifact.types.repository_summary.RepositorySummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> RepositorySummaryList:
    import capo_codeartifact.types.repository_summary

    out: RepositorySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codeartifact.types.repository_summary.deserialize_json(item))
    return out
