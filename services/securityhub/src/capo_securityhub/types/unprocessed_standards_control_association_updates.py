"""Generated from Smithy shape ``com.amazonaws.securityhub#UnprocessedStandardsControlAssociationUpdates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.unprocessed_standards_control_association_update

UnprocessedStandardsControlAssociationUpdates: TypeAlias = list[
    "capo_securityhub.types.unprocessed_standards_control_association_update.UnprocessedStandardsControlAssociationUpdate"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UnprocessedStandardsControlAssociationUpdates:
    import capo_securityhub.types.unprocessed_standards_control_association_update

    out: UnprocessedStandardsControlAssociationUpdates = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.unprocessed_standards_control_association_update._deserialize_json(
                item
            )
        )
    return out
