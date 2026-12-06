"""Generated from Smithy shape ``com.amazonaws.networkmanager#DryRunFilterMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.dry_run_filter_values
    import capo_networkmanager.types.filter_name

DryRunFilterMap: TypeAlias = dict[
    "capo_networkmanager.types.filter_name.FilterName",
    "capo_networkmanager.types.dry_run_filter_values.DryRunFilterValues",
]


# --- restJson1 ser/de ---
def serialize_json(input_to_serialize: DryRunFilterMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_networkmanager.types.dry_run_filter_values

        out[key] = capo_networkmanager.types.dry_run_filter_values.serialize_json(value)
    return out


def deserialize_json(data: dict) -> DryRunFilterMap:
    out: DryRunFilterMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_networkmanager.types.dry_run_filter_values

        out[key] = capo_networkmanager.types.dry_run_filter_values.deserialize_json(
            value
        )
    return out
