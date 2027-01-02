"""Generated from Smithy shape ``com.amazonaws.cleanrooms#GetProtectedQueryInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.membership_identifier
    import capo_cleanrooms.types.protected_query_identifier


class GetProtectedQueryInput(TypedDict, closed=True):
    membership_identifier: (
        "capo_cleanrooms.types.membership_identifier.MembershipIdentifier"
    )
    """<p>The identifier for a membership in a protected query instance.</p>"""
    protected_query_identifier: (
        "capo_cleanrooms.types.protected_query_identifier.ProtectedQueryIdentifier"
    )
    """<p>The identifier for a protected query instance.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetProtectedQueryInput) -> dict:
    out: dict = {}
    return out
