"""Generated from Smithy shape ``com.amazonaws.customerprofiles#DeleteSegmentSubscriptionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.name


class DeleteSegmentSubscriptionRequest(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the domain.</p>"""
    segment_definition_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the segment definition. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteSegmentSubscriptionRequest) -> dict:
    out: dict = {}
    return out
