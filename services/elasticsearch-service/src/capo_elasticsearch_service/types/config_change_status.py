"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#ConfigChangeStatus``."""

from typing import Literal, TypeAlias, cast

ConfigChangeStatus: TypeAlias = Literal[
    "Pending",
    "Initializing",
    "Validating",
    "ValidationFailed",
    "ApplyingChanges",
    "Completed",
    "PendingUserInput",
    "Cancelled",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ConfigChangeStatus:
    return cast(ConfigChangeStatus, data)
