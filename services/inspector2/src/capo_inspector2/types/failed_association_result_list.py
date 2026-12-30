"""Generated from Smithy shape ``com.amazonaws.inspector2#FailedAssociationResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.failed_association_result

FailedAssociationResultList: TypeAlias = list[
    "capo_inspector2.types.failed_association_result.FailedAssociationResult"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> FailedAssociationResultList:
    import capo_inspector2.types.failed_association_result

    out: FailedAssociationResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_inspector2.types.failed_association_result.deserialize_json(item)
        )
    return out
