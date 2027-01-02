"""Generated from Smithy shape ``com.amazonaws.outposts#Subscription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.currency_code
    import capo_outposts.types.iso8601_timestamp
    import capo_outposts.types.nullable_double
    import capo_outposts.types.order_id_list
    import capo_outposts.types.string
    import capo_outposts.types.subscription_status
    import capo_outposts.types.subscription_type


class Subscription(TypedDict, closed=True):
    subscription_id: NotRequired["capo_outposts.types.string.String"]
    """<p>The ID of the subscription that appears on the Amazon Web Services Billing Center console.</p>"""
    subscription_type: NotRequired[
        "capo_outposts.types.subscription_type.SubscriptionType"
    ]
    """<p>The type of subscription which can be one of the following:</p> <ul> <li> <p> <b>ORIGINAL</b> - The first order on the Amazon Web Services Outposts.</p> </li> <li> <p> <b>RENEWAL</b> - Renewal requests, both month to month and longer term.</p> </li> <li> <p> <b>CAPACITY_INCREASE</b> - Capacity scaling orders.</p> </li> </ul>"""
    subscription_status: NotRequired[
        "capo_outposts.types.subscription_status.SubscriptionStatus"
    ]
    """<p>The status of subscription which can be one of the following:</p> <ul> <li> <p> <b>INACTIVE</b> - Subscription requests that are inactive.</p> </li> <li> <p> <b>ACTIVE</b> - Subscription requests that are in progress and have an end date in the future.</p> </li> <li> <p> <b>PENDING</b> - Subscription has been created but billing has not yet commenced because the subscription begin date has not been reached.</p> </li> <li> <p> <b>CANCELLED</b> - Subscription requests that are cancelled.</p> </li> </ul>"""
    order_ids: NotRequired["capo_outposts.types.order_id_list.OrderIdList"]
    """<p>The order ID for your subscription.</p>"""
    begin_date: NotRequired["capo_outposts.types.iso8601_timestamp.ISO8601Timestamp"]
    """<p>The date your subscription starts.</p>"""
    end_date: NotRequired["capo_outposts.types.iso8601_timestamp.ISO8601Timestamp"]
    """<p>The date your subscription ends.</p>"""
    currency: NotRequired["capo_outposts.types.currency_code.CurrencyCode"]
    """<p>The currency of the subscription price. Currently only <code>USD</code> is supported.</p>"""
    monthly_recurring_price: NotRequired[
        "capo_outposts.types.nullable_double.NullableDouble"
    ]
    """<p>The amount you are billed each month in the subscription period.</p>"""
    upfront_price: NotRequired["capo_outposts.types.nullable_double.NullableDouble"]
    """<p>The amount billed when the subscription is created. This is a one-time charge.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Subscription:
    out: Subscription = {}  # type: ignore[typeddict-item]
    if data.get("SubscriptionId") is not None:
        out["subscription_id"] = data["SubscriptionId"]
    if data.get("SubscriptionType") is not None:
        import capo_outposts.types.subscription_type

        out["subscription_type"] = (
            capo_outposts.types.subscription_type._deserialize_json(
                data["SubscriptionType"]
            )
        )
    if data.get("SubscriptionStatus") is not None:
        import capo_outposts.types.subscription_status

        out["subscription_status"] = (
            capo_outposts.types.subscription_status._deserialize_json(
                data["SubscriptionStatus"]
            )
        )
    if data.get("OrderIds") is not None:
        import capo_outposts.types.order_id_list

        out["order_ids"] = capo_outposts.types.order_id_list._deserialize_json(
            data["OrderIds"]
        )
    if data.get("BeginDate") is not None:
        import capo_outposts.types.iso8601_timestamp

        out["begin_date"] = capo_outposts.types.iso8601_timestamp._deserialize_json(
            data["BeginDate"]
        )
    if data.get("EndDate") is not None:
        import capo_outposts.types.iso8601_timestamp

        out["end_date"] = capo_outposts.types.iso8601_timestamp._deserialize_json(
            data["EndDate"]
        )
    if data.get("Currency") is not None:
        import capo_outposts.types.currency_code

        out["currency"] = capo_outposts.types.currency_code._deserialize_json(
            data["Currency"]
        )
    if data.get("MonthlyRecurringPrice") is not None:
        out["monthly_recurring_price"] = float(data["MonthlyRecurringPrice"])
    if data.get("UpfrontPrice") is not None:
        out["upfront_price"] = float(data["UpfrontPrice"])
    return out
