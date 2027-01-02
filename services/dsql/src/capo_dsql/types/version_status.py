"""Generated from Smithy shape ``com.amazonaws.dsql#VersionStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of the most recent action for a major version of a cluster.</p>"""
VersionStatus: TypeAlias = Literal[
    "IN_PROGRESS",
    "PENDING_MULTI_REGION_SYNC",
    "COMPLETE",
    "FAILED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> VersionStatus:
    return cast(VersionStatus, data)
