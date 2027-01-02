"""Generated from Smithy shape ``com.amazonaws.account#RegionOptStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_account.types.region_opt_status

RegionOptStatusList: TypeAlias = list[
    "capo_account.types.region_opt_status.RegionOptStatus"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RegionOptStatusList) -> list:
    return list(value)
