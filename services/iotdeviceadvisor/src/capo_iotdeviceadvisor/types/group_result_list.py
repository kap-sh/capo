"""Generated from Smithy shape ``com.amazonaws.iotdeviceadvisor#GroupResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotdeviceadvisor.types.group_result

GroupResultList: TypeAlias = list[
    "capo_iotdeviceadvisor.types.group_result.GroupResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GroupResultList:
    import capo_iotdeviceadvisor.types.group_result

    out: GroupResultList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotdeviceadvisor.types.group_result._deserialize_json(item))
    return out
