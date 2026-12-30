"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#UpgradeStatus``."""

from typing import Literal, TypeAlias, cast

UpgradeStatus: TypeAlias = Literal[
    "IN_PROGRESS",
    "SUCCEEDED",
    "SUCCEEDED_WITH_ISSUES",
    "FAILED",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> UpgradeStatus:
    return cast(UpgradeStatus, data)
