"""Generated from Smithy shape ``com.amazonaws.route53domains#ListOperationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route_53_domains.types.list_operations_sort_attribute_name
    import capo_route_53_domains.types.operation_status_list
    import capo_route_53_domains.types.operation_type_list
    import capo_route_53_domains.types.page_marker
    import capo_route_53_domains.types.page_max_items
    import capo_route_53_domains.types.sort_order
    import capo_route_53_domains.types.timestamp


class ListOperationsRequest(TypedDict, closed=True):
    submitted_since: NotRequired["capo_route_53_domains.types.timestamp.Timestamp"]
    """<p>An optional parameter that lets you get information about all the operations that you submitted after a specified date and time. Specify the date and time in Unix time format and Coordinated Universal time (UTC).</p>"""
    marker: NotRequired["capo_route_53_domains.types.page_marker.PageMarker"]
    """<p>For an initial request for a list of operations, omit this element. If the number of operations that are not yet complete is greater than the value that you specified for <code>MaxItems</code>, you can use <code>Marker</code> to return additional operations. Get the value of <code>NextPageMarker</code> from the previous response, and submit another request that includes the value of <code>NextPageMarker</code> in the <code>Marker</code> element.</p>"""
    max_items: NotRequired["capo_route_53_domains.types.page_max_items.PageMaxItems"]
    """<p>Number of domains to be returned.</p> <p>Default: 20</p>"""
    status: NotRequired[
        "capo_route_53_domains.types.operation_status_list.OperationStatusList"
    ]
    """<p> The status of the operations. </p>"""
    type: NotRequired[
        "capo_route_53_domains.types.operation_type_list.OperationTypeList"
    ]
    """<p> An arrays of the domains operation types. </p>"""
    sort_by: NotRequired[
        "capo_route_53_domains.types.list_operations_sort_attribute_name.ListOperationsSortAttributeName"
    ]
    """<p> The sort type for returned values. </p>"""
    sort_order: NotRequired["capo_route_53_domains.types.sort_order.SortOrder"]
    """<p> The sort order for returned values, either ascending or descending. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListOperationsRequest) -> dict:
    out: dict = {}
    if "submitted_since" in value:
        import capo_route_53_domains.types.timestamp

        out["SubmittedSince"] = (
            capo_route_53_domains.types.timestamp._serialize_aws_json_1_1(
                value["submitted_since"]
            )
        )
    if "marker" in value:
        out["Marker"] = value["marker"]
    if "max_items" in value:
        out["MaxItems"] = value["max_items"]
    if "status" in value:
        import capo_route_53_domains.types.operation_status_list

        out["Status"] = (
            capo_route_53_domains.types.operation_status_list._serialize_aws_json_1_1(
                value["status"]
            )
        )
    if "type" in value:
        import capo_route_53_domains.types.operation_type_list

        out["Type"] = (
            capo_route_53_domains.types.operation_type_list._serialize_aws_json_1_1(
                value["type"]
            )
        )
    if "sort_by" in value:
        import capo_route_53_domains.types.list_operations_sort_attribute_name

        out["SortBy"] = (
            capo_route_53_domains.types.list_operations_sort_attribute_name._serialize_aws_json_1_1(
                value["sort_by"]
            )
        )
    if "sort_order" in value:
        import capo_route_53_domains.types.sort_order

        out["SortOrder"] = (
            capo_route_53_domains.types.sort_order._serialize_aws_json_1_1(
                value["sort_order"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListOperationsRequest) -> dict:
    out: dict = {}
    if "submitted_since" in value:
        import capo_route_53_domains.types.timestamp

        out["SubmittedSince"] = capo_route_53_domains.types.timestamp._serialize_cbor(
            value["submitted_since"]
        )
    if "marker" in value:
        out["Marker"] = value["marker"]
    if "max_items" in value:
        out["MaxItems"] = value["max_items"]
    if "status" in value:
        import capo_route_53_domains.types.operation_status_list

        out["Status"] = (
            capo_route_53_domains.types.operation_status_list._serialize_cbor(
                value["status"]
            )
        )
    if "type" in value:
        import capo_route_53_domains.types.operation_type_list

        out["Type"] = capo_route_53_domains.types.operation_type_list._serialize_cbor(
            value["type"]
        )
    if "sort_by" in value:
        import capo_route_53_domains.types.list_operations_sort_attribute_name

        out["SortBy"] = (
            capo_route_53_domains.types.list_operations_sort_attribute_name._serialize_cbor(
                value["sort_by"]
            )
        )
    if "sort_order" in value:
        import capo_route_53_domains.types.sort_order

        out["SortOrder"] = capo_route_53_domains.types.sort_order._serialize_cbor(
            value["sort_order"]
        )
    return out
