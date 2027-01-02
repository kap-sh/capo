"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityBlockOffering``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boxed_integer
    import capo_ec2.types.capacity_block_offering_segment_set
    import capo_ec2.types.capacity_reservation_tenancy
    import capo_ec2.types.integer
    import capo_ec2.types.millisecond_date_time
    import capo_ec2.types.offering_id
    import capo_ec2.types.string


class CapacityBlockOffering(TypedDict, closed=True):
    capacity_block_offering_id: NotRequired["capo_ec2.types.offering_id.OfferingId"]
    """<p>The ID of the Capacity Block offering.</p>"""
    instance_type: NotRequired["capo_ec2.types.string.String"]
    """<p>The instance type of the Capacity Block offering.</p>"""
    availability_zone: NotRequired["capo_ec2.types.string.String"]
    """<p>The Availability Zone of the Capacity Block offering.</p>"""
    instance_count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of instances in the Capacity Block offering.</p>"""
    start_date: NotRequired["capo_ec2.types.millisecond_date_time.MillisecondDateTime"]
    """<p>The start date of the Capacity Block offering.</p>"""
    end_date: NotRequired["capo_ec2.types.millisecond_date_time.MillisecondDateTime"]
    """<p>The end date of the Capacity Block offering.</p>"""
    capacity_block_duration_hours: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of hours (in addition to <code>capacityBlockDurationMinutes</code>) for the duration of the Capacity Block reservation. For example, if a Capacity Block starts at <b>04:55</b> and ends at <b>11:30</b>, the hours field would be <b>6</b>.</p>"""
    upfront_fee: NotRequired["capo_ec2.types.string.String"]
    """<p>The total price to be paid up front.</p>"""
    currency_code: NotRequired["capo_ec2.types.string.String"]
    """<p>The currency of the payment for the Capacity Block.</p>"""
    tenancy: NotRequired[
        "capo_ec2.types.capacity_reservation_tenancy.CapacityReservationTenancy"
    ]
    """<p>The tenancy of the Capacity Block.</p>"""
    ultraserver_type: NotRequired["capo_ec2.types.string.String"]
    """<p>The EC2 UltraServer type of the Capacity Block offering.</p>"""
    ultraserver_count: NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"]
    """<p>The number of EC2 UltraServers in the offering.</p>"""
    capacity_block_duration_minutes: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of minutes (in addition to <code>capacityBlockDurationHours</code>) for the duration of the Capacity Block reservation. For example, if a Capacity Block starts at <b>08:55</b> and ends at <b>11:30</b>, the minutes field would be <b>35</b>.</p>"""
    zone_type: NotRequired["capo_ec2.types.string.String"]
    """<p>The type of zone where the Capacity Block offering is available.</p>"""
    capacity_block_offering_segments: NotRequired[
        "capo_ec2.types.capacity_block_offering_segment_set.CapacityBlockOfferingSegmentSet"
    ]
    """<p>The individual segments that compose the Capacity Block offering. Each segment describes a distinct block of capacity with its own Availability Zone, instance type, schedule, and pricing.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CapacityBlockOffering:
    out: CapacityBlockOffering = {}  # type: ignore[typeddict-item]
    child_capacity_block_offering_id = el.find("capacityBlockOfferingId")
    if child_capacity_block_offering_id is not None:
        out["capacity_block_offering_id"] = str(
            child_capacity_block_offering_id.text or ""
        )
    child_instance_type = el.find("instanceType")
    if child_instance_type is not None:
        out["instance_type"] = str(child_instance_type.text or "")
    child_availability_zone = el.find("availabilityZone")
    if child_availability_zone is not None:
        out["availability_zone"] = str(child_availability_zone.text or "")
    child_instance_count = el.find("instanceCount")
    if child_instance_count is not None:
        out["instance_count"] = int(child_instance_count.text or "")
    child_start_date = el.find("startDate")
    if child_start_date is not None:
        import capo_ec2.types.millisecond_date_time

        out["start_date"] = capo_ec2.types.millisecond_date_time._deserialize_ec2_query(
            child_start_date
        )
    child_end_date = el.find("endDate")
    if child_end_date is not None:
        import capo_ec2.types.millisecond_date_time

        out["end_date"] = capo_ec2.types.millisecond_date_time._deserialize_ec2_query(
            child_end_date
        )
    child_capacity_block_duration_hours = el.find("capacityBlockDurationHours")
    if child_capacity_block_duration_hours is not None:
        out["capacity_block_duration_hours"] = int(
            child_capacity_block_duration_hours.text or ""
        )
    child_upfront_fee = el.find("upfrontFee")
    if child_upfront_fee is not None:
        out["upfront_fee"] = str(child_upfront_fee.text or "")
    child_currency_code = el.find("currencyCode")
    if child_currency_code is not None:
        out["currency_code"] = str(child_currency_code.text or "")
    child_tenancy = el.find("tenancy")
    if child_tenancy is not None:
        import capo_ec2.types.capacity_reservation_tenancy

        out["tenancy"] = (
            capo_ec2.types.capacity_reservation_tenancy._deserialize_ec2_query(
                child_tenancy
            )
        )
    child_ultraserver_type = el.find("ultraserverType")
    if child_ultraserver_type is not None:
        out["ultraserver_type"] = str(child_ultraserver_type.text or "")
    child_ultraserver_count = el.find("ultraserverCount")
    if child_ultraserver_count is not None:
        out["ultraserver_count"] = int(child_ultraserver_count.text or "")
    child_capacity_block_duration_minutes = el.find("capacityBlockDurationMinutes")
    if child_capacity_block_duration_minutes is not None:
        out["capacity_block_duration_minutes"] = int(
            child_capacity_block_duration_minutes.text or ""
        )
    child_zone_type = el.find("zoneType")
    if child_zone_type is not None:
        out["zone_type"] = str(child_zone_type.text or "")
    child_capacity_block_offering_segments = el.find("capacityBlockOfferingSegmentSet")
    if child_capacity_block_offering_segments is not None:
        import capo_ec2.types.capacity_block_offering_segment_set

        out["capacity_block_offering_segments"] = (
            capo_ec2.types.capacity_block_offering_segment_set._deserialize_ec2_query(
                child_capacity_block_offering_segments
            )
        )
    return out
