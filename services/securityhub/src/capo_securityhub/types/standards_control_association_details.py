"""Generated from Smithy shape ``com.amazonaws.securityhub#StandardsControlAssociationDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.standards_control_association_detail

StandardsControlAssociationDetails: TypeAlias = list[
    "capo_securityhub.types.standards_control_association_detail.StandardsControlAssociationDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StandardsControlAssociationDetails:
    import capo_securityhub.types.standards_control_association_detail

    out: StandardsControlAssociationDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.standards_control_association_detail._deserialize_json(
                item
            )
        )
    return out
