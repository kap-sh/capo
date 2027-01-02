"""Generated from Smithy shape ``com.amazonaws.servicecatalog#SearchProductsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.page_token
    import capo_service_catalog.types.product_view_aggregations
    import capo_service_catalog.types.product_view_summaries


class SearchProductsOutput(TypedDict, closed=True):
    product_view_summaries: NotRequired[
        "capo_service_catalog.types.product_view_summaries.ProductViewSummaries"
    ]
    """<p>Information about the product views.</p>"""
    product_view_aggregations: NotRequired[
        "capo_service_catalog.types.product_view_aggregations.ProductViewAggregations"
    ]
    """<p>The product view aggregations.</p>"""
    next_page_token: NotRequired["capo_service_catalog.types.page_token.PageToken"]
    """<p>The page token to use to retrieve the next set of results. If there are no additional results, this value is null.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SearchProductsOutput:
    out: SearchProductsOutput = {}  # type: ignore[typeddict-item]
    if data.get("ProductViewSummaries") is not None:
        import capo_service_catalog.types.product_view_summaries

        out["product_view_summaries"] = (
            capo_service_catalog.types.product_view_summaries._deserialize_aws_json_1_1(
                data["ProductViewSummaries"]
            )
        )
    if data.get("ProductViewAggregations") is not None:
        import capo_service_catalog.types.product_view_aggregations

        out["product_view_aggregations"] = (
            capo_service_catalog.types.product_view_aggregations._deserialize_aws_json_1_1(
                data["ProductViewAggregations"]
            )
        )
    if data.get("NextPageToken") is not None:
        out["next_page_token"] = data["NextPageToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> SearchProductsOutput:
    out: SearchProductsOutput = {}  # type: ignore[typeddict-item]
    if data.get("ProductViewSummaries") is not None:
        import capo_service_catalog.types.product_view_summaries

        out["product_view_summaries"] = (
            capo_service_catalog.types.product_view_summaries._deserialize_cbor(
                data["ProductViewSummaries"]
            )
        )
    if data.get("ProductViewAggregations") is not None:
        import capo_service_catalog.types.product_view_aggregations

        out["product_view_aggregations"] = (
            capo_service_catalog.types.product_view_aggregations._deserialize_cbor(
                data["ProductViewAggregations"]
            )
        )
    if data.get("NextPageToken") is not None:
        out["next_page_token"] = data["NextPageToken"]
    return out
