"""Generated from Smithy shape ``com.amazonaws.ec2#ReservationValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class ReservationValue(TypedDict, closed=True):
    hourly_price: NotRequired["capo_ec2.types.string.String"]
    """<p>The hourly rate of the reservation.</p>"""
    remaining_total_value: NotRequired["capo_ec2.types.string.String"]
    """<p>The balance of the total value (the sum of remainingUpfrontValue + hourlyPrice * number of hours remaining).</p>"""
    remaining_upfront_value: NotRequired["capo_ec2.types.string.String"]
    """<p>The remaining upfront cost of the reservation.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ReservationValue:
    out: ReservationValue = {}  # type: ignore[typeddict-item]
    child_hourly_price = el.find("hourlyPrice")
    if child_hourly_price is not None:
        out["hourly_price"] = str(child_hourly_price.text or "")
    child_remaining_total_value = el.find("remainingTotalValue")
    if child_remaining_total_value is not None:
        out["remaining_total_value"] = str(child_remaining_total_value.text or "")
    child_remaining_upfront_value = el.find("remainingUpfrontValue")
    if child_remaining_upfront_value is not None:
        out["remaining_upfront_value"] = str(child_remaining_upfront_value.text or "")
    return out
