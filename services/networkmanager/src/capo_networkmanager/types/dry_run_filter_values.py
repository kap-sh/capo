"""Generated from Smithy shape ``com.amazonaws.networkmanager#DryRunFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.filter_value

DryRunFilterValues: TypeAlias = list[
    "capo_networkmanager.types.filter_value.FilterValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DryRunFilterValues) -> list:
    return list(value)
