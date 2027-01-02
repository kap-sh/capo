"""Generated from Smithy shape ``com.amazonaws.qbusiness#AssociatedGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.associated_group

AssociatedGroups: TypeAlias = list[
    "capo_qbusiness.types.associated_group.AssociatedGroup"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssociatedGroups:
    import capo_qbusiness.types.associated_group

    out: AssociatedGroups = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qbusiness.types.associated_group._deserialize_json(item))
    return out
