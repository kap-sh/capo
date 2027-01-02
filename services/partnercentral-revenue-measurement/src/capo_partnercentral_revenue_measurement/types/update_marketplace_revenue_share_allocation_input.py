"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#UpdateMarketplaceRevenueShareAllocationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.allocation_status
    import capo_partnercentral_revenue_measurement.types.catalog_name
    import capo_partnercentral_revenue_measurement.types.client_token
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_allocation_id
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_identifier
    import capo_partnercentral_revenue_measurement.types.revenue_share_percent
    import capo_partnercentral_revenue_measurement.types.revision_token


class UpdateMarketplaceRevenueShareAllocationInput(TypedDict, closed=True):
    catalog: "capo_partnercentral_revenue_measurement.types.catalog_name.CatalogName"
    """<p>The catalog containing the allocation.</p>"""
    marketplace_revenue_share_identifier: NotRequired[
        "capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_identifier.MarketplaceRevenueShareIdentifier"
    ]
    """<p>The parent marketplace revenue share, by ID (mrs-...) or ARN.</p>"""
    marketplace_revenue_share_allocation_id: "capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_allocation_id.MarketplaceRevenueShareAllocationId"
    """<p>The identifier of the allocation to update.</p>"""
    marketplace_revenue_share_revision: (
        "capo_partnercentral_revenue_measurement.types.revision_token.RevisionToken"
    )
    """<p>The current revision of the parent share. Must match for optimistic concurrency control.</p>"""
    client_token: NotRequired[
        "capo_partnercentral_revenue_measurement.types.client_token.ClientToken"
    ]
    """<p>A unique token to ensure idempotency of the update request.</p>"""
    revenue_share_percent: NotRequired[
        "capo_partnercentral_revenue_measurement.types.revenue_share_percent.RevenueSharePercent"
    ]
    """<p>The new revenue share percentage. Only modifiable on future-dated allocations.</p>"""
    status: NotRequired[
        "capo_partnercentral_revenue_measurement.types.allocation_status.AllocationStatus"
    ]
    """<p>The new status. Set to INACTIVE for soft-delete. Only modifiable on future-dated allocations.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateMarketplaceRevenueShareAllocationInput) -> dict:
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
    out["MarketplaceRevenueShareRevision"] = value["marketplace_revenue_share_revision"]
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    if "revenue_share_percent" in value:
        out["RevenueSharePercent"] = value["revenue_share_percent"]
    if "status" in value:
        import capo_partnercentral_revenue_measurement.types.allocation_status

        out["Status"] = (
            capo_partnercentral_revenue_measurement.types.allocation_status._serialize_cbor(
                value["status"]
            )
        )
    return out
