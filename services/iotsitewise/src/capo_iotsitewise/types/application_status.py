"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ApplicationStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>Current status of the application</p>"""
ApplicationStatus: TypeAlias = Literal[
    "CREATING",
    "ACTIVE",
    "DELETING",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ApplicationStatus:
    return cast(ApplicationStatus, data)
