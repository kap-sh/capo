"""Generated from Smithy shape ``com.amazonaws.sesv2#GetEmailIdentityPoliciesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.identity


class GetEmailIdentityPoliciesRequest(TypedDict, closed=True):
    email_identity: "capo_sesv2.types.identity.Identity"
    """<p>The email identity.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetEmailIdentityPoliciesRequest) -> dict:
    out: dict = {}
    return out
