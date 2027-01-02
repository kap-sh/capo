"""Generated from Smithy shape ``com.amazonaws.quicksight#FailedToUpdateAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.failed_to_update_association

FailedToUpdateAssociationList: TypeAlias = list[
    "capo_quicksight.types.failed_to_update_association.FailedToUpdateAssociation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FailedToUpdateAssociationList:
    import capo_quicksight.types.failed_to_update_association

    out: FailedToUpdateAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.failed_to_update_association._deserialize_json(item)
        )
    return out
