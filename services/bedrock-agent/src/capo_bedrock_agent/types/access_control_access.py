"""Generated from Smithy shape ``com.amazonaws.bedrockagent#AccessControlAccess``."""

from typing import Literal, TypeAlias

"""<p>The access level for an access control entry.</p>"""
AccessControlAccess: TypeAlias = Literal[
    "ALLOW",
    "DENY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AccessControlAccess) -> str:
    return value
