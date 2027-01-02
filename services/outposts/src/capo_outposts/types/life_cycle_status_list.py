"""Generated from Smithy shape ``com.amazonaws.outposts#LifeCycleStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.life_cycle_status

LifeCycleStatusList: TypeAlias = list[
    "capo_outposts.types.life_cycle_status.LifeCycleStatus"
]


# --- restJson1 ser/de ---
def _serialize_json(value: LifeCycleStatusList) -> list:
    return list(value)
