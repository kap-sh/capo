"""Generated from Smithy shape ``com.amazonaws.route53domains#ListOperationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route_53_domains.types.operation_summary_list
    import capo_route_53_domains.types.page_marker


class ListOperationsResponse(TypedDict, closed=True):
    operations: NotRequired[
        "capo_route_53_domains.types.operation_summary_list.OperationSummaryList"
    ]
    """<p>Lists summaries of the operations.</p>"""
    next_page_marker: NotRequired["capo_route_53_domains.types.page_marker.PageMarker"]
    """<p>If there are more operations than you specified for <code>MaxItems</code> in the request, submit another request and include the value of <code>NextPageMarker</code> in the value of <code>Marker</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListOperationsResponse:
    out: ListOperationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Operations") is not None:
        import capo_route_53_domains.types.operation_summary_list

        out["operations"] = (
            capo_route_53_domains.types.operation_summary_list._deserialize_aws_json_1_1(
                data["Operations"]
            )
        )
    if data.get("NextPageMarker") is not None:
        out["next_page_marker"] = data["NextPageMarker"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListOperationsResponse:
    out: ListOperationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Operations") is not None:
        import capo_route_53_domains.types.operation_summary_list

        out["operations"] = (
            capo_route_53_domains.types.operation_summary_list._deserialize_cbor(
                data["Operations"]
            )
        )
    if data.get("NextPageMarker") is not None:
        out["next_page_marker"] = data["NextPageMarker"]
    return out
