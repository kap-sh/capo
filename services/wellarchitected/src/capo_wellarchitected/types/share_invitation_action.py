"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ShareInvitationAction``."""

from typing import Literal, TypeAlias

"""<p>Share invitation action taken by contributor.</p>"""
ShareInvitationAction: TypeAlias = Literal[
    "ACCEPT",
    "REJECT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ShareInvitationAction) -> str:
    return value
