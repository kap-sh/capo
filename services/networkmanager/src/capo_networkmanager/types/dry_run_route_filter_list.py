"""Generated from Smithy shape ``com.amazonaws.networkmanager#DryRunRouteFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.constrained_string

DryRunRouteFilterList: TypeAlias = list[
    "capo_networkmanager.types.constrained_string.ConstrainedString"
]


# --- restJson1 ser/de ---
def serialize_json(value: DryRunRouteFilterList) -> list:
    return list(value)


def deserialize_json(data: list) -> DryRunRouteFilterList:
    return [item for item in data if item is not None]
