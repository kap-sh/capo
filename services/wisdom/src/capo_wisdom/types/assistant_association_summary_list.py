"""Generated from Smithy shape ``com.amazonaws.wisdom#AssistantAssociationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wisdom.types.assistant_association_summary

AssistantAssociationSummaryList: TypeAlias = list[
    "capo_wisdom.types.assistant_association_summary.AssistantAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssistantAssociationSummaryList:
    import capo_wisdom.types.assistant_association_summary

    out: AssistantAssociationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wisdom.types.assistant_association_summary._deserialize_json(item)
        )
    return out
