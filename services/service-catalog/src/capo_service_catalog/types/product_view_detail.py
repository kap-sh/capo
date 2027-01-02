"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ProductViewDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.created_time
    import capo_service_catalog.types.product_view_summary
    import capo_service_catalog.types.resource_arn
    import capo_service_catalog.types.source_connection_detail
    import capo_service_catalog.types.status


class ProductViewDetail(TypedDict, closed=True):
    product_view_summary: NotRequired[
        "capo_service_catalog.types.product_view_summary.ProductViewSummary"
    ]
    """<p>Summary information about the product view.</p>"""
    status: NotRequired["capo_service_catalog.types.status.Status"]
    """<p>The status of the product.</p> <ul> <li> <p> <code>AVAILABLE</code> - The product is ready for use.</p> </li> <li> <p> <code>CREATING</code> - Product creation has started; the product is not ready for use.</p> </li> <li> <p> <code>FAILED</code> - An action failed.</p> </li> </ul>"""
    product_arn: NotRequired["capo_service_catalog.types.resource_arn.ResourceARN"]
    """<p>The ARN of the product.</p>"""
    created_time: NotRequired["capo_service_catalog.types.created_time.CreatedTime"]
    """<p>The UTC time stamp of the creation time.</p>"""
    source_connection: NotRequired[
        "capo_service_catalog.types.source_connection_detail.SourceConnectionDetail"
    ]
    """<p>A top level <code>ProductViewDetail</code> response containing details about the product’s connection. Service Catalog returns this field for the <code>CreateProduct</code>, <code>UpdateProduct</code>, <code>DescribeProductAsAdmin</code>, and <code>SearchProductAsAdmin</code> APIs. This response contains the same fields as the <code>ConnectionParameters</code> request, with the addition of the <code>LastSync</code> response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ProductViewDetail:
    out: ProductViewDetail = {}  # type: ignore[typeddict-item]
    if data.get("ProductViewSummary") is not None:
        import capo_service_catalog.types.product_view_summary

        out["product_view_summary"] = (
            capo_service_catalog.types.product_view_summary._deserialize_aws_json_1_1(
                data["ProductViewSummary"]
            )
        )
    if data.get("Status") is not None:
        import capo_service_catalog.types.status

        out["status"] = capo_service_catalog.types.status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("ProductARN") is not None:
        out["product_arn"] = data["ProductARN"]
    if data.get("CreatedTime") is not None:
        import capo_service_catalog.types.created_time

        out["created_time"] = (
            capo_service_catalog.types.created_time._deserialize_aws_json_1_1(
                data["CreatedTime"]
            )
        )
    if data.get("SourceConnection") is not None:
        import capo_service_catalog.types.source_connection_detail

        out["source_connection"] = (
            capo_service_catalog.types.source_connection_detail._deserialize_aws_json_1_1(
                data["SourceConnection"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ProductViewDetail:
    out: ProductViewDetail = {}  # type: ignore[typeddict-item]
    if data.get("ProductViewSummary") is not None:
        import capo_service_catalog.types.product_view_summary

        out["product_view_summary"] = (
            capo_service_catalog.types.product_view_summary._deserialize_cbor(
                data["ProductViewSummary"]
            )
        )
    if data.get("Status") is not None:
        import capo_service_catalog.types.status

        out["status"] = capo_service_catalog.types.status._deserialize_cbor(
            data["Status"]
        )
    if data.get("ProductARN") is not None:
        out["product_arn"] = data["ProductARN"]
    if data.get("CreatedTime") is not None:
        import capo_service_catalog.types.created_time

        out["created_time"] = capo_service_catalog.types.created_time._deserialize_cbor(
            data["CreatedTime"]
        )
    if data.get("SourceConnection") is not None:
        import capo_service_catalog.types.source_connection_detail

        out["source_connection"] = (
            capo_service_catalog.types.source_connection_detail._deserialize_cbor(
                data["SourceConnection"]
            )
        )
    return out
