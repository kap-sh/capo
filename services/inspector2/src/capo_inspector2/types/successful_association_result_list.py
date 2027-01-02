"""Generated from Smithy shape ``com.amazonaws.inspector2#SuccessfulAssociationResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.successful_association_result

SuccessfulAssociationResultList: TypeAlias = list[
    "capo_inspector2.types.successful_association_result.SuccessfulAssociationResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SuccessfulAssociationResultList:
    import capo_inspector2.types.successful_association_result

    out: SuccessfulAssociationResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_inspector2.types.successful_association_result._deserialize_json(item)
        )
    return out
