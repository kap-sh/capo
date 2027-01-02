"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#GetMarketplaceRevenueShareAllocationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.catalog_name
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_allocation_id
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_identifier
    import capo_partnercentral_revenue_measurement.types.revision_token


class GetMarketplaceRevenueShareAllocationInput(TypedDict, closed=True):
    catalog: "capo_partnercentral_revenue_measurement.types.catalog_name.CatalogName"
    """<p>The catalog that the allocation belongs to.</p>"""
    marketplace_revenue_share_identifier: NotRequired[
        "capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_identifier.MarketplaceRevenueShareIdentifier"
    ]
    """<p>The parent marketplace revenue share, by ID (mrs-...) or ARN.</p>"""
    marketplace_revenue_share_allocation_id: "capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_allocation_id.MarketplaceRevenueShareAllocationId"
    """<p>The unique identifier of the allocation to retrieve.</p>"""
    marketplace_revenue_share_revision: NotRequired[
        "capo_partnercentral_revenue_measurement.types.revision_token.RevisionToken"
    ]
    """<p>The revision of the parent marketplace revenue share at which to retrieve the allocation. Omit to return the latest.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetMarketplaceRevenueShareAllocationInput) -> dict:
    out: dict = {}
    import capo_partnercentral_revenue_measurement.types.catalog_name

    out["Catalog"] = (
        capo_partnercentral_revenue_measurement.types.catalog_name._serialize_cbor(
            value["catalog"]
        )
    )
    if "marketplace_revenue_share_identifier" in value:
        out["MarketplaceRevenueShareIdentifier"] = value[
            "marketplace_revenue_share_identifier"
        ]
    out["MarketplaceRevenueShareAllocationId"] = value[
        "marketplace_revenue_share_allocation_id"
    ]
    if "marketplace_revenue_share_revision" in value:
        out["MarketplaceRevenueShareRevision"] = value[
            "marketplace_revenue_share_revision"
        ]
    return out
