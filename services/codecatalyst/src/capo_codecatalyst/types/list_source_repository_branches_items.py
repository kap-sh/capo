"""Generated from Smithy shape ``com.amazonaws.codecatalyst#ListSourceRepositoryBranchesItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecatalyst.types.list_source_repository_branches_item

ListSourceRepositoryBranchesItems: TypeAlias = list[
    "capo_codecatalyst.types.list_source_repository_branches_item.ListSourceRepositoryBranchesItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListSourceRepositoryBranchesItems:
    import capo_codecatalyst.types.list_source_repository_branches_item

    out: ListSourceRepositoryBranchesItems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codecatalyst.types.list_source_repository_branches_item._deserialize_json(
                item
            )
        )
    return out
