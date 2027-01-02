"""Generated from Smithy shape ``com.amazonaws.servicecatalog#SearchProductsAsAdminInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.accept_language
    import capo_service_catalog.types.id
    import capo_service_catalog.types.page_size
    import capo_service_catalog.types.page_token
    import capo_service_catalog.types.product_source
    import capo_service_catalog.types.product_view_filters
    import capo_service_catalog.types.product_view_sort_by
    import capo_service_catalog.types.sort_order


class SearchProductsAsAdminInput(TypedDict, closed=True):
    accept_language: NotRequired[
        "capo_service_catalog.types.accept_language.AcceptLanguage"
    ]
    """<p>The language code.</p> <ul> <li> <p> <code>jp</code> - Japanese</p> </li> <li> <p> <code>zh</code> - Chinese</p> </li> </ul>"""
    portfolio_id: NotRequired["capo_service_catalog.types.id.Id"]
    """<p>The portfolio identifier.</p>"""
    filters: NotRequired[
        "capo_service_catalog.types.product_view_filters.ProductViewFilters"
    ]
    """<p>The search filters. If no search filters are specified, the output includes all products to which the administrator has access.</p>"""
    sort_by: NotRequired[
        "capo_service_catalog.types.product_view_sort_by.ProductViewSortBy"
    ]
    """<p>The sort field. If no value is specified, the results are not sorted.</p>"""
    sort_order: NotRequired["capo_service_catalog.types.sort_order.SortOrder"]
    """<p>The sort order. If no value is specified, the results are not sorted.</p>"""
    page_token: NotRequired["capo_service_catalog.types.page_token.PageToken"]
    """<p>The page token for the next set of results. To retrieve the first set of results, use null.</p>"""
    page_size: NotRequired["capo_service_catalog.types.page_size.PageSize"]
    """<p>The maximum number of items to return with this call.</p>"""
    product_source: NotRequired[
        "capo_service_catalog.types.product_source.ProductSource"
    ]
    """<p>Access level of the source of the product.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SearchProductsAsAdminInput) -> dict:
    out: dict = {}
    if "accept_language" in value:
        out["AcceptLanguage"] = value["accept_language"]
    if "portfolio_id" in value:
        out["PortfolioId"] = value["portfolio_id"]
    if "filters" in value:
        import capo_service_catalog.types.product_view_filters

        out["Filters"] = (
            capo_service_catalog.types.product_view_filters._serialize_aws_json_1_1(
                value["filters"]
            )
        )
    if "sort_by" in value:
        import capo_service_catalog.types.product_view_sort_by

        out["SortBy"] = (
            capo_service_catalog.types.product_view_sort_by._serialize_aws_json_1_1(
                value["sort_by"]
            )
        )
    if "sort_order" in value:
        import capo_service_catalog.types.sort_order

        out["SortOrder"] = (
            capo_service_catalog.types.sort_order._serialize_aws_json_1_1(
                value["sort_order"]
            )
        )
    if "page_token" in value:
        out["PageToken"] = value["page_token"]
    if "page_size" in value:
        out["PageSize"] = value["page_size"]
    if "product_source" in value:
        import capo_service_catalog.types.product_source

        out["ProductSource"] = (
            capo_service_catalog.types.product_source._serialize_aws_json_1_1(
                value["product_source"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SearchProductsAsAdminInput) -> dict:
    out: dict = {}
    if "accept_language" in value:
        out["AcceptLanguage"] = value["accept_language"]
    if "portfolio_id" in value:
        out["PortfolioId"] = value["portfolio_id"]
    if "filters" in value:
        import capo_service_catalog.types.product_view_filters

        out["Filters"] = (
            capo_service_catalog.types.product_view_filters._serialize_cbor(
                value["filters"]
            )
        )
    if "sort_by" in value:
        import capo_service_catalog.types.product_view_sort_by

        out["SortBy"] = capo_service_catalog.types.product_view_sort_by._serialize_cbor(
            value["sort_by"]
        )
    if "sort_order" in value:
        import capo_service_catalog.types.sort_order

        out["SortOrder"] = capo_service_catalog.types.sort_order._serialize_cbor(
            value["sort_order"]
        )
    if "page_token" in value:
        out["PageToken"] = value["page_token"]
    if "page_size" in value:
        out["PageSize"] = value["page_size"]
    if "product_source" in value:
        import capo_service_catalog.types.product_source

        out["ProductSource"] = (
            capo_service_catalog.types.product_source._serialize_cbor(
                value["product_source"]
            )
        )
    return out
