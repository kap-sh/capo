"""Generated from Smithy shape ``com.amazonaws.bedrockagent#AccessControlPrincipalType``."""

from typing import Literal, TypeAlias

"""<p>The type of principal in an access control entry.</p>"""
AccessControlPrincipalType: TypeAlias = Literal["USER",]


# --- restJson1 ser/de ---
def _serialize_json(value: AccessControlPrincipalType) -> str:
    return value
