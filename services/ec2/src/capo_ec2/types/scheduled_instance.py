"""Generated from Smithy shape ``com.amazonaws.ec2#ScheduledInstance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.date_time
    import capo_ec2.types.integer
    import capo_ec2.types.scheduled_instance_recurrence
    import capo_ec2.types.string


class ScheduledInstance(TypedDict, closed=True):
    availability_zone: NotRequired["capo_ec2.types.string.String"]
    """<p>The Availability Zone.</p>"""
    create_date: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>The date when the Scheduled Instance was purchased.</p>"""
    hourly_price: NotRequired["capo_ec2.types.string.String"]
    """<p>The hourly price for a single instance.</p>"""
    instance_count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of instances.</p>"""
    instance_type: NotRequired["capo_ec2.types.string.String"]
    """<p>The instance type.</p>"""
    network_platform: NotRequired["capo_ec2.types.string.String"]
    """<p>The network platform.</p>"""
    next_slot_start_time: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>The time for the next schedule to start.</p>"""
    platform: NotRequired["capo_ec2.types.string.String"]
    """<p>The platform (<code>Linux/UNIX</code> or <code>Windows</code>).</p>"""
    previous_slot_end_time: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>The time that the previous schedule ended or will end.</p>"""
    recurrence: NotRequired[
        "capo_ec2.types.scheduled_instance_recurrence.ScheduledInstanceRecurrence"
    ]
    """<p>The schedule recurrence.</p>"""
    scheduled_instance_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The Scheduled Instance ID.</p>"""
    slot_duration_in_hours: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of hours in the schedule.</p>"""
    term_end_date: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>The end date for the Scheduled Instance.</p>"""
    term_start_date: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>The start date for the Scheduled Instance.</p>"""
    total_scheduled_instance_hours: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The total number of hours for a single instance for the entire term.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ScheduledInstance:
    out: ScheduledInstance = {}  # type: ignore[typeddict-item]
    child_availability_zone = el.find("availabilityZone")
    if child_availability_zone is not None:
        out["availability_zone"] = str(child_availability_zone.text or "")
    child_create_date = el.find("createDate")
    if child_create_date is not None:
        import capo_ec2.types.date_time

        out["create_date"] = capo_ec2.types.date_time._deserialize_ec2_query(
            child_create_date
        )
    child_hourly_price = el.find("hourlyPrice")
    if child_hourly_price is not None:
        out["hourly_price"] = str(child_hourly_price.text or "")
    child_instance_count = el.find("instanceCount")
    if child_instance_count is not None:
        out["instance_count"] = int(child_instance_count.text or "")
    child_instance_type = el.find("instanceType")
    if child_instance_type is not None:
        out["instance_type"] = str(child_instance_type.text or "")
    child_network_platform = el.find("networkPlatform")
    if child_network_platform is not None:
        out["network_platform"] = str(child_network_platform.text or "")
    child_next_slot_start_time = el.find("nextSlotStartTime")
    if child_next_slot_start_time is not None:
        import capo_ec2.types.date_time

        out["next_slot_start_time"] = capo_ec2.types.date_time._deserialize_ec2_query(
            child_next_slot_start_time
        )
    child_platform = el.find("platform")
    if child_platform is not None:
        out["platform"] = str(child_platform.text or "")
    child_previous_slot_end_time = el.find("previousSlotEndTime")
    if child_previous_slot_end_time is not None:
        import capo_ec2.types.date_time

        out["previous_slot_end_time"] = capo_ec2.types.date_time._deserialize_ec2_query(
            child_previous_slot_end_time
        )
    child_recurrence = el.find("recurrence")
    if child_recurrence is not None:
        import capo_ec2.types.scheduled_instance_recurrence

        out["recurrence"] = (
            capo_ec2.types.scheduled_instance_recurrence._deserialize_ec2_query(
                child_recurrence
            )
        )
    child_scheduled_instance_id = el.find("scheduledInstanceId")
    if child_scheduled_instance_id is not None:
        out["scheduled_instance_id"] = str(child_scheduled_instance_id.text or "")
    child_slot_duration_in_hours = el.find("slotDurationInHours")
    if child_slot_duration_in_hours is not None:
        out["slot_duration_in_hours"] = int(child_slot_duration_in_hours.text or "")
    child_term_end_date = el.find("termEndDate")
    if child_term_end_date is not None:
        import capo_ec2.types.date_time

        out["term_end_date"] = capo_ec2.types.date_time._deserialize_ec2_query(
            child_term_end_date
        )
    child_term_start_date = el.find("termStartDate")
    if child_term_start_date is not None:
        import capo_ec2.types.date_time

        out["term_start_date"] = capo_ec2.types.date_time._deserialize_ec2_query(
            child_term_start_date
        )
    child_total_scheduled_instance_hours = el.find("totalScheduledInstanceHours")
    if child_total_scheduled_instance_hours is not None:
        out["total_scheduled_instance_hours"] = int(
            child_total_scheduled_instance_hours.text or ""
        )
    return out
