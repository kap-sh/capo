"""Generated from Smithy shape ``com.amazonaws.securityhub#StandardsControlAssociationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.standards_control_association_summary

StandardsControlAssociationSummaries: TypeAlias = list[
    "capo_securityhub.types.standards_control_association_summary.StandardsControlAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StandardsControlAssociationSummaries:
    import capo_securityhub.types.standards_control_association_summary

    out: StandardsControlAssociationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.standards_control_association_summary._deserialize_json(
                item
            )
        )
    return out
