"""Generated from Smithy shape ``com.amazonaws.opensearch#ReservedInstanceOffering``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.double
    import capo_opensearch.types.guid
    import capo_opensearch.types.integer
    import capo_opensearch.types.open_search_partition_instance_type
    import capo_opensearch.types.recurring_charge_list
    import capo_opensearch.types.reserved_instance_payment_option
    import capo_opensearch.types.string


class ReservedInstanceOffering(TypedDict, closed=True):
    reserved_instance_offering_id: NotRequired["capo_opensearch.types.guid.GUID"]
    """<p>The unique identifier of the Reserved Instance offering.</p>"""
    instance_type: NotRequired[
        "capo_opensearch.types.open_search_partition_instance_type.OpenSearchPartitionInstanceType"
    ]
    """<p>The OpenSearch instance type offered by the Reserved Instance offering.</p>"""
    duration: "capo_opensearch.types.integer.Integer"
    """<p>The duration, in seconds, for which the offering will reserve the OpenSearch instance.</p>"""
    fixed_price: NotRequired["capo_opensearch.types.double.Double"]
    """<p>The upfront fixed charge you will pay to purchase the specific Reserved Instance offering.</p>"""
    usage_price: NotRequired["capo_opensearch.types.double.Double"]
    """<p>The hourly rate at which you're charged for the domain using this Reserved Instance.</p>"""
    currency_code: NotRequired["capo_opensearch.types.string.String"]
    """<p>The currency code for the Reserved Instance offering.</p>"""
    payment_option: NotRequired[
        "capo_opensearch.types.reserved_instance_payment_option.ReservedInstancePaymentOption"
    ]
    """<p>Payment option for the Reserved Instance offering</p>"""
    recurring_charges: NotRequired[
        "capo_opensearch.types.recurring_charge_list.RecurringChargeList"
    ]
    """<p>The recurring charge to your account, regardless of whether you creates any domains using the offering.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReservedInstanceOffering:
    out: ReservedInstanceOffering = {}  # type: ignore[typeddict-item]
    if data.get("ReservedInstanceOfferingId") is not None:
        out["reserved_instance_offering_id"] = data["ReservedInstanceOfferingId"]
    if data.get("InstanceType") is not None:
        import capo_opensearch.types.open_search_partition_instance_type

        out["instance_type"] = (
            capo_opensearch.types.open_search_partition_instance_type._deserialize_json(
                data["InstanceType"]
            )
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
