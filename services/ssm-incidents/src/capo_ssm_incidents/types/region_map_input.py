"""Generated from Smithy shape ``com.amazonaws.ssmincidents#RegionMapInput``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_incidents.types.region_map_input_value
    import capo_ssm_incidents.types.region_name

RegionMapInput: TypeAlias = dict[
    "capo_ssm_incidents.types.region_name.RegionName",
    "capo_ssm_incidents.types.region_map_input_value.RegionMapInputValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: RegionMapInput) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_ssm_incidents.types.region_map_input_value

        out[key] = capo_ssm_incidents.types.region_map_input_value._serialize_json(
            value
        )
    return out
