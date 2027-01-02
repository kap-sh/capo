"""Generated from Smithy shape ``com.amazonaws.networkmanager#ServiceInsertionActionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.service_insertion_action

ServiceInsertionActionList: TypeAlias = list[
    "capo_networkmanager.types.service_insertion_action.ServiceInsertionAction"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceInsertionActionList:
    import capo_networkmanager.types.service_insertion_action

    out: ServiceInsertionActionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkmanager.types.service_insertion_action._deserialize_json(item)
        )
    return out
