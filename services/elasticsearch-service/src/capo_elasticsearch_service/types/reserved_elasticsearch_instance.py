"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#ReservedElasticsearchInstance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.double
    import capo_elasticsearch_service.types.es_partition_instance_type
    import capo_elasticsearch_service.types.guid
    import capo_elasticsearch_service.types.integer
    import capo_elasticsearch_service.types.recurring_charge_list
    import capo_elasticsearch_service.types.reservation_token
    import capo_elasticsearch_service.types.reserved_elasticsearch_instance_payment_option
    import capo_elasticsearch_service.types.string
    import capo_elasticsearch_service.types.update_timestamp


class ReservedElasticsearchInstance(TypedDict, closed=True):
    reservation_name: NotRequired[
        "capo_elasticsearch_service.types.reservation_token.ReservationToken"
    ]
    """<p>The customer-specified identifier to track this reservation.</p>"""
    reserved_elasticsearch_instance_id: NotRequired[
        "capo_elasticsearch_service.types.guid.GUID"
    ]
    """<p>The unique identifier for the reservation.</p>"""
    reserved_elasticsearch_instance_offering_id: NotRequired[
        "capo_elasticsearch_service.types.string.String"
    ]
    """<p>The offering identifier.</p>"""
    elasticsearch_instance_type: NotRequired[
        "capo_elasticsearch_service.types.es_partition_instance_type.ESPartitionInstanceType"
    ]
    """<p>The Elasticsearch instance type offered by the reserved instance offering.</p>"""
    start_time: NotRequired[
        "capo_elasticsearch_service.types.update_timestamp.UpdateTimestamp"
    ]
    """<p>The time the reservation started.</p>"""
    duration: "capo_elasticsearch_service.types.integer.Integer"
    """<p>The duration, in seconds, for which the Elasticsearch instance is reserved.</p>"""
    fixed_price: NotRequired["capo_elasticsearch_service.types.double.Double"]
    """<p>The upfront fixed charge you will paid to purchase the specific reserved Elasticsearch instance offering. </p>"""
    usage_price: NotRequired["capo_elasticsearch_service.types.double.Double"]
    """<p>The rate you are charged for each hour for the domain that is using this reserved instance.</p>"""
    currency_code: NotRequired["capo_elasticsearch_service.types.string.String"]
    """<p>The currency code for the reserved Elasticsearch instance offering.</p>"""
    elasticsearch_instance_count: "capo_elasticsearch_service.types.integer.Integer"
    """<p>The number of Elasticsearch instances that have been reserved.</p>"""
    state: NotRequired["capo_elasticsearch_service.types.string.String"]
    """<p>The state of the reserved Elasticsearch instance.</p>"""
    payment_option: NotRequired[
        "capo_elasticsearch_service.types.reserved_elasticsearch_instance_payment_option.ReservedElasticsearchInstancePaymentOption"
    ]
    """<p>The payment option as defined in the reserved Elasticsearch instance offering.</p>"""
    recurring_charges: NotRequired[
        "capo_elasticsearch_service.types.recurring_charge_list.RecurringChargeList"
    ]
    """<p>The charge to your account regardless of whether you are creating any domains using the instance offering.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReservedElasticsearchInstance:
    out: ReservedElasticsearchInstance = {}  # type: ignore[typeddict-item]
    if data.get("ReservationName") is not None:
        out["reservation_name"] = data["ReservationName"]
    if data.get("ReservedElasticsearchInstanceId") is not None:
        out["reserved_elasticsearch_instance_id"] = data[
            "ReservedElasticsearchInstanceId"
        ]
    if data.get("ReservedElasticsearchInstanceOfferingId") is not None:
        out["reserved_elasticsearch_instance_offering_id"] = data[
            "ReservedElasticsearchInstanceOfferingId"
        ]
    if data.get("ElasticsearchInstanceType") is not None:
        import capo_elasticsearch_service.types.es_partition_instance_type

        out["elasticsearch_instance_type"] = (
            capo_elasticsearch_service.types.es_partition_instance_type._deserialize_json(
                data["ElasticsearchInstanceType"]
            )
        )
    if data.get("StartTime") is not None:
        import capo_elasticsearch_service.types.update_timestamp

        out["start_time"] = (
            capo_elasticsearch_service.types.update_timestamp._deserialize_json(
                data["StartTime"]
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
    if data.get("ElasticsearchInstanceCount") is not None:
        out["elasticsearch_instance_count"] = data["ElasticsearchInstanceCount"]
    else:
        out["elasticsearch_instance_count"] = 0
    if data.get("State") is not None:
        out["state"] = data["State"]
    if data.get("PaymentOption") is not None:
        import capo_elasticsearch_service.types.reserved_elasticsearch_instance_payment_option

        out["payment_option"] = (
            capo_elasticsearch_service.types.reserved_elasticsearch_instance_payment_option._deserialize_json(
                data["PaymentOption"]
            )
        )
    if data.get("RecurringCharges") is not None:
        import capo_elasticsearch_service.types.recurring_charge_list

        out["recurring_charges"] = (
            capo_elasticsearch_service.types.recurring_charge_list._deserialize_json(
                data["RecurringCharges"]
            )
        )
    return out
