"""Generated from Smithy shape ``com.amazonaws.securityhub#StandardsControlAssociationIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.standards_control_association_id

StandardsControlAssociationIds: TypeAlias = list[
    "capo_securityhub.types.standards_control_association_id.StandardsControlAssociationId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: StandardsControlAssociationIds) -> list:
    import capo_securityhub.types.standards_control_association_id

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.standards_control_association_id._serialize_json(
                item
            )
        )
    return out
