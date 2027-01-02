"""Generated from Smithy shape ``com.amazonaws.migrationhubrefactorspaces#CidrBlocks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migration_hub_refactor_spaces.types.cidr_block

CidrBlocks: TypeAlias = list[
    "capo_migration_hub_refactor_spaces.types.cidr_block.CidrBlock"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CidrBlocks:
    return [item for item in data if item is not None]
