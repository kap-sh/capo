"""Generated from Smithy shape ``com.amazonaws.codecatalyst#ListSourceRepositoriesItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecatalyst.types.list_source_repositories_item

ListSourceRepositoriesItems: TypeAlias = list[
    "capo_codecatalyst.types.list_source_repositories_item.ListSourceRepositoriesItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListSourceRepositoriesItems:
    import capo_codecatalyst.types.list_source_repositories_item

    out: ListSourceRepositoriesItems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codecatalyst.types.list_source_repositories_item._deserialize_json(
                item
            )
        )
    return out
