"""Generated from Smithy shape ``com.amazonaws.securityhub#UnprocessedStandardsControlAssociations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.unprocessed_standards_control_association

UnprocessedStandardsControlAssociations: TypeAlias = list[
    "capo_securityhub.types.unprocessed_standards_control_association.UnprocessedStandardsControlAssociation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UnprocessedStandardsControlAssociations:
    import capo_securityhub.types.unprocessed_standards_control_association

    out: UnprocessedStandardsControlAssociations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.unprocessed_standards_control_association._deserialize_json(
                item
            )
        )
    return out
