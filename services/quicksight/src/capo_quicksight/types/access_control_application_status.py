"""Generated from Smithy shape ``com.amazonaws.quicksight#AccessControlApplicationStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of an access control application. Valid values are <code>ENABLED</code> and <code>DISABLED</code>.</p>"""
AccessControlApplicationStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AccessControlApplicationStatus) -> str:
    return value


def _deserialize_json(data: str) -> AccessControlApplicationStatus:
    return cast(AccessControlApplicationStatus, data)
