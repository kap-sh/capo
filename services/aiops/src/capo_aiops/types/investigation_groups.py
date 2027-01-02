"""Generated from Smithy shape ``com.amazonaws.aiops#InvestigationGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_aiops.types.list_investigation_groups_model

InvestigationGroups: TypeAlias = list[
    "capo_aiops.types.list_investigation_groups_model.ListInvestigationGroupsModel"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InvestigationGroups:
    import capo_aiops.types.list_investigation_groups_model

    out: InvestigationGroups = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_aiops.types.list_investigation_groups_model._deserialize_json(item)
        )
    return out
