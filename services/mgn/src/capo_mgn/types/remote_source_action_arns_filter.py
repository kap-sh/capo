"""Generated from Smithy shape ``com.amazonaws.mgn#RemoteSourceActionArnsFilter``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.remote_source_action_arn

RemoteSourceActionArnsFilter: TypeAlias = list[
    "capo_mgn.types.remote_source_action_arn.RemoteSourceActionArn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RemoteSourceActionArnsFilter) -> list:
    return list(value)
