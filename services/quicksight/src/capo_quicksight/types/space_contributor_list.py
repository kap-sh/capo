"""Generated from Smithy shape ``com.amazonaws.quicksight#SpaceContributorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.space_contributor

SpaceContributorList: TypeAlias = list[
    "capo_quicksight.types.space_contributor.SpaceContributor"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SpaceContributorList:
    import capo_quicksight.types.space_contributor

    out: SpaceContributorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.space_contributor._deserialize_json(item))
    return out
