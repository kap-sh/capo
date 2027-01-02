"""Generated from Smithy shape ``com.amazonaws.wafv2#ListSettlementRecordsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.currency
    import capo_wafv2.types.monetization_filter_list
    import capo_wafv2.types.next_marker
    import capo_wafv2.types.scope
    import capo_wafv2.types.settlement_record_limit
    import capo_wafv2.types.settlement_sort_by
    import capo_wafv2.types.sort_order
    import capo_wafv2.types.time_window


class ListSettlementRecordsRequest(TypedDict, closed=True):
    time_window: "capo_wafv2.types.time_window.TimeWindow"
    """<p>The time range for the query. Specify start and end timestamps.</p>"""
    scope: "capo_wafv2.types.scope.Scope"
    """<p>Specifies whether this is for a Amazon CloudFront distribution (<code>CLOUDFRONT</code>) or for a regional application (<code>REGIONAL</code>).</p>"""
    currency: "capo_wafv2.types.currency.Currency"
    """<p>The currency for the amounts in the response.</p>"""
    filters: NotRequired[
        "capo_wafv2.types.monetization_filter_list.MonetizationFilterList"
    ]
    """<p>Optional filters to narrow the results. You can filter by payer address, status, source name, network, or other settlement fields.</p>"""
    sort_by: NotRequired["capo_wafv2.types.settlement_sort_by.SettlementSortBy"]
    """<p>The field to sort settlement records by: <code>TIMESTAMP</code>, <code>AMOUNT</code>, <code>NAME</code>, or <code>STATUS</code>.</p>"""
    sort_order: NotRequired["capo_wafv2.types.sort_order.SortOrder"]
    """<p>The sort order: <code>ASC</code> for ascending or <code>DESC</code> for descending.</p>"""
    limit: NotRequired["capo_wafv2.types.settlement_record_limit.SettlementRecordLimit"]
    """<p>The maximum number of settlement records to return. Minimum: 1. Maximum: 100.</p>"""
    next_marker: NotRequired["capo_wafv2.types.next_marker.NextMarker"]
    """<p>When you get a paginated response, this marker indicates that additional results are available.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListSettlementRecordsRequest) -> dict:
    out: dict = {}
    import capo_wafv2.types.time_window

    out["TimeWindow"] = capo_wafv2.types.time_window._serialize_aws_json_1_1(
        value["time_window"]
    )
    import capo_wafv2.types.scope

    out["Scope"] = capo_wafv2.types.scope._serialize_aws_json_1_1(value["scope"])
    import capo_wafv2.types.currency

    out["Currency"] = capo_wafv2.types.currency._serialize_aws_json_1_1(
        value["currency"]
    )
    if "filters" in value:
        import capo_wafv2.types.monetization_filter_list

        out["Filters"] = (
            capo_wafv2.types.monetization_filter_list._serialize_aws_json_1_1(
                value["filters"]
            )
        )
    if "sort_by" in value:
        import capo_wafv2.types.settlement_sort_by

        out["SortBy"] = capo_wafv2.types.settlement_sort_by._serialize_aws_json_1_1(
            value["sort_by"]
        )
    if "sort_order" in value:
        import capo_wafv2.types.sort_order

        out["SortOrder"] = capo_wafv2.types.sort_order._serialize_aws_json_1_1(
            value["sort_order"]
        )
    if "limit" in value:
        out["Limit"] = value["limit"]
    if "next_marker" in value:
        out["NextMarker"] = value["next_marker"]
    return out
