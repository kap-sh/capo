"""Generated from Smithy shape ``com.amazonaws.opensearch#ReservedInstance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.double
    import capo_opensearch.types.guid
    import capo_opensearch.types.integer
    import capo_opensearch.types.long
    import capo_opensearch.types.open_search_partition_instance_type
    import capo_opensearch.types.recurring_charge_list
    import capo_opensearch.types.reservation_token
    import capo_opensearch.types.reserved_instance_payment_option
    import capo_opensearch.types.string
    import capo_opensearch.types.update_timestamp


class ReservedInstance(TypedDict, closed=True):
    reservation_name: NotRequired[
        "capo_opensearch.types.reservation_token.ReservationToken"
    ]
    """<p>The customer-specified identifier to track this reservation.</p>"""
    reserved_instance_id: NotRequired["capo_opensearch.types.guid.GUID"]
    """<p>The unique identifier for the reservation.</p>"""
    billing_subscription_id: NotRequired["capo_opensearch.types.long.Long"]
    """<p>The unique identifier of the billing subscription.</p>"""
    reserved_instance_offering_id: NotRequired["capo_opensearch.types.string.String"]
    """<p>The unique identifier of the Reserved Instance offering.</p>"""
    instance_type: NotRequired[
        "capo_opensearch.types.open_search_partition_instance_type.OpenSearchPartitionInstanceType"
    ]
    """<p>The OpenSearch instance type offered by theReserved Instance offering.</p>"""
    start_time: NotRequired["capo_opensearch.types.update_timestamp.UpdateTimestamp"]
    """<p>The date and time when the reservation was purchased.</p>"""
    duration: "capo_opensearch.types.integer.Integer"
    """<p>The duration, in seconds, for which the OpenSearch instance is reserved.</p>"""
    fixed_price: NotRequired["capo_opensearch.types.double.Double"]
    """<p>The upfront fixed charge you will paid to purchase the specific Reserved Instance offering.</p>"""
    usage_price: NotRequired["capo_opensearch.types.double.Double"]
    """<p>The hourly rate at which you're charged for the domain using this Reserved Instance.</p>"""
    currency_code: NotRequired["capo_opensearch.types.string.String"]
    """<p>The currency code for the offering.</p>"""
    instance_count: "capo_opensearch.types.integer.Integer"
    """<p>The number of OpenSearch instances that have been reserved.</p>"""
    state: NotRequired["capo_opensearch.types.string.String"]
    """<p>The state of the Reserved Instance.</p>"""
    payment_option: NotRequired[
        "capo_opensearch.types.reserved_instance_payment_option.ReservedInstancePaymentOption"
    ]
    """<p>The payment option as defined in the Reserved Instance offering.</p>"""
    recurring_charges: NotRequired[
        "capo_opensearch.types.recurring_charge_list.RecurringChargeList"
    ]
    """<p>The recurring charge to your account, regardless of whether you create any domains using the Reserved Instance offering.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReservedInstance:
    out: ReservedInstance = {}  # type: ignore[typeddict-item]
    if data.get("ReservationName") is not None:
        out["reservation_name"] = data["ReservationName"]
    if data.get("ReservedInstanceId") is not None:
        out["reserved_instance_id"] = data["ReservedInstanceId"]
    if data.get("BillingSubscriptionId") is not None:
        out["billing_subscription_id"] = data["BillingSubscriptionId"]
    if data.get("ReservedInstanceOfferingId") is not None:
        out["reserved_instance_offering_id"] = data["ReservedInstanceOfferingId"]
    if data.get("InstanceType") is not None:
        import capo_opensearch.types.open_search_partition_instance_type

        out["instance_type"] = (
            capo_opensearch.types.open_search_partition_instance_type._deserialize_json(
                data["InstanceType"]
            )
        )
    if data.get("StartTime") is not None:
        import capo_opensearch.types.update_timestamp

        out["start_time"] = capo_opensearch.types.update_timestamp._deserialize_json(
            data["StartTime"]
        )
    if data.get("Duration") is not None:
        out["duration"] = data["Duration"]
    else:
        out["duration"] = 0
    if data.get("FixedPrice") is not None:
        out["fixed_price"] = float(data["FixedPrice"])
    if data.get("UsagePrice") is not None:
        out["usage_price"] = float(data["UsagePrice"])
    if data.get("CurrencyCode") is not None:
        out["currency_code"] = data["CurrencyCode"]
    if data.get("InstanceCount") is not None:
        out["instance_count"] = data["InstanceCount"]
    else:
        out["instance_count"] = 0
    if data.get("State") is not None:
        out["state"] = data["State"]
    if data.get("PaymentOption") is not None:
        import capo_opensearch.types.reserved_instance_payment_option

        out["payment_option"] = (
            capo_opensearch.types.reserved_instance_payment_option._deserialize_json(
                data["PaymentOption"]
            )
        )
    if data.get("RecurringCharges") is not None:
        import capo_opensearch.types.recurring_charge_list

        out["recurring_charges"] = (
            capo_opensearch.types.recurring_charge_list._deserialize_json(
                data["RecurringCharges"]
            )
        )
    return out
