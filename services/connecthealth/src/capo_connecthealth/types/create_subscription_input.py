"""Generated from Smithy shape ``com.amazonaws.connecthealth#CreateSubscriptionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connecthealth.types.domain_id


class CreateSubscriptionInput(TypedDict, closed=True):
    domain_id: "capo_connecthealth.types.domain_id.DomainId"
    """<p>The unique identifier of the parent Domain.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateSubscriptionInput) -> dict:
    out: dict = {}
    return out
