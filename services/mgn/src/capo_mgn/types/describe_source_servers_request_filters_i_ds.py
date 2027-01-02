"""Generated from Smithy shape ``com.amazonaws.mgn#DescribeSourceServersRequestFiltersIDs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.source_server_id

DescribeSourceServersRequestFiltersIDs: TypeAlias = list[
    "capo_mgn.types.source_server_id.SourceServerID"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeSourceServersRequestFiltersIDs) -> list:
    return list(value)
