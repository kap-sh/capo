"""Generated from Smithy shape ``com.amazonaws.route53domains#ViewBillingResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route_53_domains.types.billing_records
    import capo_route_53_domains.types.page_marker


class ViewBillingResponse(TypedDict, closed=True):
    next_page_marker: NotRequired["capo_route_53_domains.types.page_marker.PageMarker"]
    """<p>If there are more billing records than you specified for <code>MaxItems</code> in the request, submit another request and include the value of <code>NextPageMarker</code> in the value of <code>Marker</code>.</p>"""
    billing_records: NotRequired[
        "capo_route_53_domains.types.billing_records.BillingRecords"
    ]
    """<p>A summary of billing records.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ViewBillingResponse:
    out: ViewBillingResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextPageMarker") is not None:
        out["next_page_marker"] = data["NextPageMarker"]
    if data.get("BillingRecords") is not None:
        import capo_route_53_domains.types.billing_records

        out["billing_records"] = (
            capo_route_53_domains.types.billing_records._deserialize_aws_json_1_1(
                data["BillingRecords"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ViewBillingResponse:
    out: ViewBillingResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextPageMarker") is not None:
        out["next_page_marker"] = data["NextPageMarker"]
    if data.get("BillingRecords") is not None:
        import capo_route_53_domains.types.billing_records

        out["billing_records"] = (
            capo_route_53_domains.types.billing_records._deserialize_cbor(
                data["BillingRecords"]
            )
        )
    return out
