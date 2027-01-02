"""Generated from Smithy shape ``com.amazonaws.rtbfabric#RuleStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>Status of a routing rule</p>"""
RuleStatus: TypeAlias = Literal[
    "CREATION_IN_PROGRESS",
    "ACTIVE",
    "UPDATE_IN_PROGRESS",
    "DELETION_IN_PROGRESS",
    "DELETED",
    "FAILED",
    "CREATE_FAILED",
    "DELETE_FAILED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> RuleStatus:
    return cast(RuleStatus, data)
