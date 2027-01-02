"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#ListMarketplaceRevenueSharesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_partnercentral_revenue_measurement.types.catalog_name
    import capo_partnercentral_revenue_measurement.types.marketplace_product_id_list
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_identifier_list
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_sort_by
    import capo_partnercentral_revenue_measurement.types.next_token
    import capo_partnercentral_revenue_measurement.types.product_code_list
    import capo_partnercentral_revenue_measurement.types.sort_order


class ListMarketplaceRevenueSharesInput(TypedDict, closed=True):
    catalog: "capo_partnercentral_revenue_measurement.types.catalog_name.CatalogName"
    """<p>The catalog to list marketplace revenue shares from.</p>"""
    identifiers: NotRequired[
        "capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_identifier_list.MarketplaceRevenueShareIdentifierList"
    ]
    """<p>Filter results to only include these marketplace revenue shares, by ID or ARN. 1 to 100 identifiers. When several filters are sent, a share must match all of them.</p>"""
    product_ids: NotRequired[
        "capo_partnercentral_revenue_measurement.types.marketplace_product_id_list.MarketplaceProductIdList"
    ]
    """<p>Filter results to the marketplace revenue shares that contain any of these products. 1 to 10 product IDs or product ARNs. Shares the caller does not own are never returned.</p>"""
    product_codes: NotRequired[
        "capo_partnercentral_revenue_measurement.types.product_code_list.ProductCodeList"
    ]
    """<p>Filter results to the marketplace revenue shares that contain a product with any of these product codes. 1 to 10 product codes.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of results to return in a single call.</p>"""
    next_token: NotRequired[
        "capo_partnercentral_revenue_measurement.types.next_token.NextToken"
    ]
    """<p>Token for pagination. Use the value returned in the previous response to retrieve the next page.</p>"""
    sort_by: NotRequired[
        "capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_sort_by.MarketplaceRevenueShareSortBy"
    ]
    """<p>The field to sort marketplace revenue shares by.</p>"""
    sort_order: NotRequired[
        "capo_partnercentral_revenue_measurement.types.sort_order.SortOrder"
    ]
    """<p>The direction to sort results.</p>"""
    created_after: NotRequired["datetime.datetime"]
    """<p>Filter results to marketplace revenue shares created at or after this timestamp (inclusive).</p>"""
    created_before: NotRequired["datetime.datetime"]
    """<p>Filter results to marketplace revenue shares created before this timestamp (exclusive).</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListMarketplaceRevenueSharesInput) -> dict:
    out: dict = {}
    import capo_partnercentral_revenue_measurement.types.catalog_name

    out["Catalog"] = (
        capo_partnercentral_revenue_measurement.types.catalog_name._serialize_cbor(
            value["catalog"]
        )
    )
    if "identifiers" in value:
        import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_identifier_list

        out["Identifiers"] = (
            capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_identifier_list._serialize_cbor(
                value["identifiers"]
            )
        )
    if "product_ids" in value:
        import capo_partnercentral_revenue_measurement.types.marketplace_product_id_list

        out["ProductIds"] = (
            capo_partnercentral_revenue_measurement.types.marketplace_product_id_list._serialize_cbor(
                value["product_ids"]
            )
        )
    if "product_codes" in value:
        import capo_partnercentral_revenue_measurement.types.product_code_list

        out["ProductCodes"] = (
            capo_partnercentral_revenue_measurement.types.product_code_list._serialize_cbor(
                value["product_codes"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "sort_by" in value:
        import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_sort_by

        out["SortBy"] = (
            capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_sort_by._serialize_cbor(
                value["sort_by"]
            )
        )
    if "sort_order" in value:
        import capo_partnercentral_revenue_measurement.types.sort_order

        out["SortOrder"] = (
            capo_partnercentral_revenue_measurement.types.sort_order._serialize_cbor(
                value["sort_order"]
            )
        )
    if "created_after" in value:
        import capo_partnercentral_revenue_measurement.types._prelude.timestamp

        out["CreatedAfter"] = (
            capo_partnercentral_revenue_measurement.types._prelude.timestamp._serialize_cbor(
                value["created_after"]
            )
        )
    if "created_before" in value:
        import capo_partnercentral_revenue_measurement.types._prelude.timestamp

        out["CreatedBefore"] = (
            capo_partnercentral_revenue_measurement.types._prelude.timestamp._serialize_cbor(
                value["created_before"]
            )
        )
    return out
