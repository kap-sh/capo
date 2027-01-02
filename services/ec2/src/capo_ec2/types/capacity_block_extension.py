"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityBlockExtension``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.availability_zone_id
    import capo_ec2.types.availability_zone_name
    import capo_ec2.types.capacity_block_extension_status
    import capo_ec2.types.capacity_reservation_id
    import capo_ec2.types.integer
    import capo_ec2.types.millisecond_date_time
    import capo_ec2.types.offering_id
    import capo_ec2.types.string


class CapacityBlockExtension(TypedDict, closed=True):
    capacity_reservation_id: NotRequired[
        "capo_ec2.types.capacity_reservation_id.CapacityReservationId"
    ]
    """<p>The reservation ID of the Capacity Block extension.</p>"""
    instance_type: NotRequired["capo_ec2.types.string.String"]
    """<p>The instance type of the Capacity Block extension.</p>"""
    instance_count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of instances in the Capacity Block extension.</p>"""
    availability_zone: NotRequired[
        "capo_ec2.types.availability_zone_name.AvailabilityZoneName"
    ]
    """<p>The Availability Zone of the Capacity Block extension.</p>"""
    availability_zone_id: NotRequired[
        "capo_ec2.types.availability_zone_id.AvailabilityZoneId"
    ]
    """<p>The Availability Zone ID of the Capacity Block extension.</p>"""
    capacity_block_extension_offering_id: NotRequired[
        "capo_ec2.types.offering_id.OfferingId"
    ]
    """<p>The ID of the Capacity Block extension offering.</p>"""
    capacity_block_extension_duration_hours: NotRequired[
        "capo_ec2.types.integer.Integer"
    ]
    """<p>The duration of the Capacity Block extension in hours.</p>"""
    capacity_block_extension_status: NotRequired[
        "capo_ec2.types.capacity_block_extension_status.CapacityBlockExtensionStatus"
    ]
    """<p>The status of the Capacity Block extension. A Capacity Block extension can have one of the following statuses:</p> <ul> <li> <p> <code>payment-pending</code> - The Capacity Block extension payment is processing. If your payment can't be processed within 12 hours, the Capacity Block extension is failed.</p> </li> <li> <p> <code>payment-failed</code> - Payment for the Capacity Block extension request was not successful.</p> </li> <li> <p> <code>payment-succeeded</code> - Payment for the Capacity Block extension request was successful. You receive an invoice that reflects the one-time upfront payment. In the invoice, you can associate the paid amount with the Capacity Block reservation ID.</p> </li> </ul>"""
    capacity_block_extension_purchase_date: NotRequired[
        "capo_ec2.types.millisecond_date_time.MillisecondDateTime"
    ]
    """<p>The date when the Capacity Block extension was purchased.</p>"""
    capacity_block_extension_start_date: NotRequired[
        "capo_ec2.types.millisecond_date_time.MillisecondDateTime"
    ]
    """<p>The start date of the Capacity Block extension.</p>"""
    capacity_block_extension_end_date: NotRequired[
        "capo_ec2.types.millisecond_date_time.MillisecondDateTime"
    ]
    """<p>The end date of the Capacity Block extension.</p>"""
    upfront_fee: NotRequired["capo_ec2.types.string.String"]
    """<p>The total price to be paid up front.</p>"""
    currency_code: NotRequired["capo_ec2.types.string.String"]
    """<p>The currency of the payment for the Capacity Block extension.</p>"""
    zone_type: NotRequired["capo_ec2.types.string.String"]
    """<p>The type of zone where the Capacity Block extension is located.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CapacityBlockExtension:
    out: CapacityBlockExtension = {}  # type: ignore[typeddict-item]
    child_capacity_reservation_id = el.find("capacityReservationId")
    if child_capacity_reservation_id is not None:
        out["capacity_reservation_id"] = str(child_capacity_reservation_id.text or "")
    child_instance_type = el.find("instanceType")
    if child_instance_type is not None:
        out["instance_type"] = str(child_instance_type.text or "")
    child_instance_count = el.find("instanceCount")
    if child_instance_count is not None:
        out["instance_count"] = int(child_instance_count.text or "")
    child_availability_zone = el.find("availabilityZone")
    if child_availability_zone is not None:
        out["availability_zone"] = str(child_availability_zone.text or "")
    child_availability_zone_id = el.find("availabilityZoneId")
    if child_availability_zone_id is not None:
        out["availability_zone_id"] = str(child_availability_zone_id.text or "")
    child_capacity_block_extension_offering_id = el.find(
        "capacityBlockExtensionOfferingId"
    )
    if child_capacity_block_extension_offering_id is not None:
        out["capacity_block_extension_offering_id"] = str(
            child_capacity_block_extension_offering_id.text or ""
        )
    child_capacity_block_extension_duration_hours = el.find(
        "capacityBlockExtensionDurationHours"
    )
    if child_capacity_block_extension_duration_hours is not None:
        out["capacity_block_extension_duration_hours"] = int(
            child_capacity_block_extension_duration_hours.text or ""
        )
    child_capacity_block_extension_status = el.find("capacityBlockExtensionStatus")
    if child_capacity_block_extension_status is not None:
        import capo_ec2.types.capacity_block_extension_status

        out["capacity_block_extension_status"] = (
            capo_ec2.types.capacity_block_extension_status._deserialize_ec2_query(
                child_capacity_block_extension_status
            )
        )
    child_capacity_block_extension_purchase_date = el.find(
        "capacityBlockExtensionPurchaseDate"
    )
    if child_capacity_block_extension_purchase_date is not None:
        import capo_ec2.types.millisecond_date_time

        out["capacity_block_extension_purchase_date"] = (
            capo_ec2.types.millisecond_date_time._deserialize_ec2_query(
                child_capacity_block_extension_purchase_date
            )
        )
    child_capacity_block_extension_start_date = el.find(
        "capacityBlockExtensionStartDate"
    )
    if child_capacity_block_extension_start_date is not None:
        import capo_ec2.types.millisecond_date_time

        out["capacity_block_extension_start_date"] = (
            capo_ec2.types.millisecond_date_time._deserialize_ec2_query(
                child_capacity_block_extension_start_date
            )
        )
    child_capacity_block_extension_end_date = el.find("capacityBlockExtensionEndDate")
    if child_capacity_block_extension_end_date is not None:
        import capo_ec2.types.millisecond_date_time

        out["capacity_block_extension_end_date"] = (
            capo_ec2.types.millisecond_date_time._deserialize_ec2_query(
                child_capacity_block_extension_end_date
            )
        )
    child_upfront_fee = el.find("upfrontFee")
    if child_upfront_fee is not None:
        out["upfront_fee"] = str(child_upfront_fee.text or "")
    child_currency_code = el.find("currencyCode")
    if child_currency_code is not None:
        out["currency_code"] = str(child_currency_code.text or "")
    child_zone_type = el.find("zoneType")
    if child_zone_type is not None:
        out["zone_type"] = str(child_zone_type.text or "")
    return out
