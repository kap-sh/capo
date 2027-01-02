"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#SelfManageTargetDestinations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.self_manage_target_destination

SelfManageTargetDestinations: TypeAlias = list[
    "capo_migrationhubstrategy.types.self_manage_target_destination.SelfManageTargetDestination"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SelfManageTargetDestinations) -> list:
    return list(value)


def _deserialize_json(data: list) -> SelfManageTargetDestinations:
    return [item for item in data if item is not None]
