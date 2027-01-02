"""Generated from Smithy shape ``com.amazonaws.outposts#OrderSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.iso8601_timestamp
    import capo_outposts.types.line_item_status_counts
    import capo_outposts.types.order_id
    import capo_outposts.types.order_status
    import capo_outposts.types.order_type
    import capo_outposts.types.outpost_id_only


class OrderSummary(TypedDict, closed=True):
    outpost_id: NotRequired["capo_outposts.types.outpost_id_only.OutpostIdOnly"]
    """<p> The ID of the Outpost. </p>"""
    order_id: NotRequired["capo_outposts.types.order_id.OrderId"]
    """<p> The ID of the order. </p>"""
    order_type: NotRequired["capo_outposts.types.order_type.OrderType"]
    """<p>The type of order.</p>"""
    status: NotRequired["capo_outposts.types.order_status.OrderStatus"]
    """<p>The status of the order.</p> <ul> <li> <p> <code>PREPARING</code> - Order is received and is being prepared.</p> </li> <li> <p> <code>IN_PROGRESS</code> - Order is either being built, shipped, or installed. For more information, see the <code>LineItem</code> status.</p> </li> <li> <p> <code>COMPLETED</code> - Order is complete.</p> </li> <li> <p> <code>CANCELLED</code> - Order is cancelled.</p> </li> <li> <p> <code>ERROR</code> - Customer should contact support.</p> </li> </ul> <note> <p>The following statuses are deprecated: <code>RECEIVED</code>, <code>PENDING</code>, <code>PROCESSING</code>, <code>INSTALLING</code>, and <code>FULFILLED</code>. </p> </note>"""
    line_item_counts_by_status: NotRequired[
        "capo_outposts.types.line_item_status_counts.LineItemStatusCounts"
    ]
    """<p> The status of all line items in the order. </p>"""
    order_submission_date: NotRequired[
        "capo_outposts.types.iso8601_timestamp.ISO8601Timestamp"
    ]
    """<p> The submission date for the order. </p>"""
    order_fulfilled_date: NotRequired[
        "capo_outposts.types.iso8601_timestamp.ISO8601Timestamp"
    ]
    """<p> The fulfilment date for the order. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OrderSummary:
    out: OrderSummary = {}  # type: ignore[typeddict-item]
    if data.get("OutpostId") is not None:
        out["outpost_id"] = data["OutpostId"]
    if data.get("OrderId") is not None:
        out["order_id"] = data["OrderId"]
    if data.get("OrderType") is not None:
        import capo_outposts.types.order_type

        out["order_type"] = capo_outposts.types.order_type._deserialize_json(
            data["OrderType"]
        )
    if data.get("Status") is not None:
        import capo_outposts.types.order_status

        out["status"] = capo_outposts.types.order_status._deserialize_json(
            data["Status"]
        )
    if data.get("LineItemCountsByStatus") is not None:
        import capo_outposts.types.line_item_status_counts

        out["line_item_counts_by_status"] = (
            capo_outposts.types.line_item_status_counts._deserialize_json(
                data["LineItemCountsByStatus"]
            )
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
    return out
