"""Generated from Smithy shape ``com.amazonaws.ssmincidents#RegionInfoMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_incidents.types.region_info
    import capo_ssm_incidents.types.region_name

RegionInfoMap: TypeAlias = dict[
    "capo_ssm_incidents.types.region_name.RegionName",
    "capo_ssm_incidents.types.region_info.RegionInfo",
]


# --- restJson1 ser/de ---
def deserialize_json(data: dict) -> RegionInfoMap:
    out: RegionInfoMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_ssm_incidents.types.region_info

        out[key] = capo_ssm_incidents.types.region_info.deserialize_json(value)
    return out
