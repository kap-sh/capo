"""Generated from Smithy shape ``com.amazonaws.customerprofiles#GetEventStreamRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.name


class GetEventStreamRequest(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the domain.</p>"""
    event_stream_name: "capo_customer_profiles.types.name.name"
    """<p>The name of the event stream provided during create operations.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetEventStreamRequest) -> dict:
    out: dict = {}
    return out
