"""Generated from Smithy shape ``com.amazonaws.codegurureviewer#RepositoryAssociationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguru_reviewer.types.repository_association_summary

RepositoryAssociationSummaries: TypeAlias = list[
    "capo_codeguru_reviewer.types.repository_association_summary.RepositoryAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RepositoryAssociationSummaries:
    import capo_codeguru_reviewer.types.repository_association_summary

    out: RepositoryAssociationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codeguru_reviewer.types.repository_association_summary._deserialize_json(
                item
            )
        )
    return out
