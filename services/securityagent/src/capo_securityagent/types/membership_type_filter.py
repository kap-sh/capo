"""Generated from Smithy shape ``com.amazonaws.securityagent#MembershipTypeFilter``."""

from typing import Literal, TypeAlias

"""<p>Filter for member type in list operations.</p>"""
MembershipTypeFilter: TypeAlias = Literal[
    "USER",
    "GROUP",
    "ALL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: MembershipTypeFilter) -> str:
    return value
