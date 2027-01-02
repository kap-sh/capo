"""Generated from Smithy shape ``com.amazonaws.ec2#ScheduledInstanceAvailability``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.date_time
    import capo_ec2.types.integer
    import capo_ec2.types.scheduled_instance_recurrence
    import capo_ec2.types.string


class ScheduledInstanceAvailability(TypedDict, closed=True):
    availability_zone: NotRequired["capo_ec2.types.string.String"]
    """<p>The Availability Zone.</p>"""
    available_instance_count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of available instances.</p>"""
    first_slot_start_time: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>The time period for the first schedule to start.</p>"""
    hourly_price: NotRequired["capo_ec2.types.string.String"]
    """<p>The hourly price for a single instance.</p>"""
    instance_type: NotRequired["capo_ec2.types.string.String"]
    """<p>The instance type. You can specify one of the C3, C4, M4, or R3 instance types.</p>"""
    max_term_duration_in_days: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The maximum term. The only possible value is 365 days.</p>"""
    min_term_duration_in_days: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The minimum term. The only possible value is 365 days.</p>"""
    network_platform: NotRequired["capo_ec2.types.string.String"]
    """<p>The network platform.</p>"""
    platform: NotRequired["capo_ec2.types.string.String"]
    """<p>The platform (<code>Linux/UNIX</code> or <code>Windows</code>).</p>"""
    purchase_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The purchase token. This token expires in two hours.</p>"""
    recurrence: NotRequired[
        "capo_ec2.types.scheduled_instance_recurrence.ScheduledInstanceRecurrence"
    ]
    """<p>The schedule recurrence.</p>"""
    slot_duration_in_hours: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of hours in the schedule.</p>"""
    total_scheduled_instance_hours: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The total number of hours for a single instance for the entire term.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ScheduledInstanceAvailability:
    out: ScheduledInstanceAvailability = {}  # type: ignore[typeddict-item]
    child_availability_zone = el.find("availabilityZone")
    if child_availability_zone is not None:
        out["availability_zone"] = str(child_availability_zone.text or "")
    child_available_instance_count = el.find("availableInstanceCount")
    if child_available_instance_count is not None:
        out["available_instance_count"] = int(child_available_instance_count.text or "")
    child_first_slot_start_time = el.find("firstSlotStartTime")
    if child_first_slot_start_time is not None:
        import capo_ec2.types.date_time

        out["first_slot_start_time"] = capo_ec2.types.date_time._deserialize_ec2_query(
            child_first_slot_start_time
        )
    child_hourly_price = el.find("hourlyPrice")
    if child_hourly_price is not None:
        out["hourly_price"] = str(child_hourly_price.text or "")
    child_instance_type = el.find("instanceType")
    if child_instance_type is not None:
        out["instance_type"] = str(child_instance_type.text or "")
    child_max_term_duration_in_days = el.find("maxTermDurationInDays")
    if child_max_term_duration_in_days is not None:
        out["max_term_duration_in_days"] = int(
            child_max_term_duration_in_days.text or ""
        )
    child_min_term_duration_in_days = el.find("minTermDurationInDays")
    if child_min_term_duration_in_days is not None:
        out["min_term_duration_in_days"] = int(
            child_min_term_duration_in_days.text or ""
        )
    child_network_platform = el.find("networkPlatform")
    if child_network_platform is not None:
        out["network_platform"] = str(child_network_platform.text or "")
    child_platform = el.find("platform")
    if child_platform is not None:
        out["platform"] = str(child_platform.text or "")
    child_purchase_token = el.find("purchaseToken")
    if child_purchase_token is not None:
        out["purchase_token"] = str(child_purchase_token.text or "")
    child_recurrence = el.find("recurrence")
    if child_recurrence is not None:
        import capo_ec2.types.scheduled_instance_recurrence

        out["recurrence"] = (
            capo_ec2.types.scheduled_instance_recurrence._deserialize_ec2_query(
                child_recurrence
            )
        )
    child_slot_duration_in_hours = el.find("slotDurationInHours")
    if child_slot_duration_in_hours is not None:
        out["slot_duration_in_hours"] = int(child_slot_duration_in_hours.text or "")
    child_total_scheduled_instance_hours = el.find("totalScheduledInstanceHours")
    if child_total_scheduled_instance_hours is not None:
        out["total_scheduled_instance_hours"] = int(
            child_total_scheduled_instance_hours.text or ""
        )
    return out
