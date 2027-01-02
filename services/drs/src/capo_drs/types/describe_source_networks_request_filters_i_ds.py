"""Generated from Smithy shape ``com.amazonaws.drs#DescribeSourceNetworksRequestFiltersIDs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.source_network_id

DescribeSourceNetworksRequestFiltersIDs: TypeAlias = list[
    "capo_drs.types.source_network_id.SourceNetworkID"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeSourceNetworksRequestFiltersIDs) -> list:
    return list(value)
