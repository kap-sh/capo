"""Generated from Smithy shape ``com.amazonaws.outposts#Order``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.iso8601_timestamp
    import capo_outposts.types.line_item_list_definition
    import capo_outposts.types.order_id
    import capo_outposts.types.order_status
    import capo_outposts.types.order_type
    import capo_outposts.types.outpost_id_only
    import capo_outposts.types.payment_option
    import capo_outposts.types.payment_term
    import capo_outposts.types.quote_identifier
    import capo_outposts.types.quote_option_identifier


class Order(TypedDict, closed=True):
    outpost_id: NotRequired["capo_outposts.types.outpost_id_only.OutpostIdOnly"]
    """<p> The ID of the Outpost in the order. </p>"""
    quote_identifier: NotRequired[
        "capo_outposts.types.quote_identifier.QuoteIdentifier"
    ]
    """<p>The ID of the quote associated with the order.</p>"""
    quote_option_identifier: NotRequired[
        "capo_outposts.types.quote_option_identifier.QuoteOptionIdentifier"
    ]
    """<p>The ID of the quote option associated with the order.</p>"""
    order_id: NotRequired["capo_outposts.types.order_id.OrderId"]
    """<p>The ID of the order.</p>"""
    status: NotRequired["capo_outposts.types.order_status.OrderStatus"]
    """<p>The status of the order.</p> <ul> <li> <p> <code>PREPARING</code> - Order is received and being prepared.</p> </li> <li> <p> <code>IN_PROGRESS</code> - Order is either being built or shipped. To get more details, see the line item status.</p> </li> <li> <p> <code>DELIVERED</code> - Order was delivered to the Outpost site.</p> </li> <li> <p> <code>COMPLETED</code> - Order is complete.</p> </li> <li> <p> <code>CANCELLED</code> - Order is cancelled.</p> </li> <li> <p> <code>ERROR</code> - Customer should contact support.</p> </li> </ul> <note> <p>The following status are deprecated: <code>RECEIVED</code>, <code>PENDING</code>, <code>PROCESSING</code>, <code>INSTALLING</code>, and <code>FULFILLED</code>. </p> </note>"""
    line_items: NotRequired[
        "capo_outposts.types.line_item_list_definition.LineItemListDefinition"
    ]
    """<p>The line items for the order</p>"""
    payment_option: NotRequired["capo_outposts.types.payment_option.PaymentOption"]
    """<p>The payment option for the order.</p>"""
    order_submission_date: NotRequired[
        "capo_outposts.types.iso8601_timestamp.ISO8601Timestamp"
    ]
    """<p>The submission date for the order.</p>"""
    order_fulfilled_date: NotRequired[
        "capo_outposts.types.iso8601_timestamp.ISO8601Timestamp"
    ]
    """<p>The fulfillment date of the order.</p>"""
    payment_term: NotRequired["capo_outposts.types.payment_term.PaymentTerm"]
    """<p>The payment term.</p>"""
    order_type: NotRequired["capo_outposts.types.order_type.OrderType"]
    """<p>The type of order.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Order:
    out: Order = {}  # type: ignore[typeddict-item]
    if data.get("OutpostId") is not None:
        out["outpost_id"] = data["OutpostId"]
    if data.get("QuoteIdentifier") is not None:
        out["quote_identifier"] = data["QuoteIdentifier"]
    if data.get("QuoteOptionIdentifier") is not None:
        out["quote_option_identifier"] = data["QuoteOptionIdentifier"]
    if data.get("OrderId") is not None:
        out["order_id"] = data["OrderId"]
    if data.get("Status") is not None:
        import capo_outposts.types.order_status

        out["status"] = capo_outposts.types.order_status._deserialize_json(
            data["Status"]
        )
    if data.get("LineItems") is not None:
        import capo_outposts.types.line_item_list_definition

        out["line_items"] = (
            capo_outposts.types.line_item_list_definition._deserialize_json(
                data["LineItems"]
            )
        )
    if data.get("PaymentOption") is not None:
        import capo_outposts.types.payment_option

        out["payment_option"] = capo_outposts.types.payment_option._deserialize_json(
            data["PaymentOption"]
        )
    if data.get("OrderSubmissionDate") is not None:
        import capo_outposts.types.iso8601_timestamp

        out["order_submission_date"] = (
            capo_outposts.types.iso8601_timestamp._deserialize_json(
                data["OrderSubmissionDate"]
            )
        )
    if data.get("OrderFulfilledDate") is not None:
        import capo_outposts.types.iso8601_timestamp

        out["order_fulfilled_date"] = (
            capo_outposts.types.iso8601_timestamp._deserialize_json(
                data["OrderFulfilledDate"]
            )
        )
    if data.get("PaymentTerm") is not None:
        import capo_outposts.types.payment_term

        out["payment_term"] = capo_outposts.types.payment_term._deserialize_json(
            data["PaymentTerm"]
        )
    if data.get("OrderType") is not None:
        import capo_outposts.types.order_type

        out["order_type"] = capo_outposts.types.order_type._deserialize_json(
            data["OrderType"]
        )
    return out
