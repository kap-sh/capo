"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#GetMarketplaceRevenueShareOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_partnercentral_revenue_measurement.types.allocation_count
    import capo_partnercentral_revenue_measurement.types.allocation_effective_date_string
    import capo_partnercentral_revenue_measurement.types.catalog_name
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_arn
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_id
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_detail_list
    import capo_partnercentral_revenue_measurement.types.revision_token


class GetMarketplaceRevenueShareOutput(TypedDict, closed=True):
    id: NotRequired[
        "capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_id.MarketplaceRevenueShareId"
    ]
    """<p>The unique identifier of the marketplace revenue share, short ID form (mrs-...).</p>"""
    arn: "capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_arn.MarketplaceRevenueShareArn"
    """<p>The Amazon Resource Name (ARN) of the marketplace revenue share.</p>"""
    catalog: "capo_partnercentral_revenue_measurement.types.catalog_name.CatalogName"
    """<p>The catalog that the marketplace revenue share belongs to.</p>"""
    products: NotRequired[
        "capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_detail_list.MarketplaceRevenueShareProductDetailList"
    ]
    """<p>The products in the marketplace revenue share, each with its typed account lists and full account IDs. Empty when the share is closed.</p>"""
    created_date: NotRequired["datetime.datetime"]
    """<p>The date when the marketplace revenue share was created.</p>"""
    last_modified_date: NotRequired["datetime.datetime"]
    """<p>The date when the marketplace revenue share was last modified.</p>"""
    revision: NotRequired[
        "capo_partnercentral_revenue_measurement.types.revision_token.RevisionToken"
    ]
    """<p>The revision of the retrieved marketplace revenue share.</p>"""
    latest_revision: NotRequired[
        "capo_partnercentral_revenue_measurement.types.revision_token.RevisionToken"
    ]
    """<p>The latest revision of the marketplace revenue share.</p>"""
    effective_from: NotRequired[
        "capo_partnercentral_revenue_measurement.types.allocation_effective_date_string.AllocationEffectiveDateString"
    ]
    """<p>The date from which this share is effective, derived from the earliest ACTIVE allocation start date (YYYY-MM-DD). Absent when no ACTIVE allocation remains.</p>"""
    effective_until: NotRequired[
        "capo_partnercentral_revenue_measurement.types.allocation_effective_date_string.AllocationEffectiveDateString"
    ]
    """<p>The date until which this share is effective, derived from the latest ACTIVE allocation end date (YYYY-MM-DD). Absent when no ACTIVE allocation remains.</p>"""
    total_active_marketplace_revenue_share_allocation_count: NotRequired[
        "capo_partnercentral_revenue_measurement.types.allocation_count.AllocationCount"
    ]
    """<p>The number of active allocations under this marketplace revenue share.</p>"""
    total_marketplace_revenue_share_allocation_count: NotRequired[
        "capo_partnercentral_revenue_measurement.types.allocation_count.AllocationCount"
    ]
    """<p>The total number of allocations under this marketplace revenue share.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetMarketplaceRevenueShareOutput) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    out["Arn"] = value["arn"]
    import capo_partnercentral_revenue_measurement.types.catalog_name

    out["Catalog"] = (
        capo_partnercentral_revenue_measurement.types.catalog_name.serialize_cbor(
            value["catalog"]
        )
    )
    if "products" in value:
        import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_detail_list

        out["Products"] = (
            capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_detail_list.serialize_cbor(
                value["products"]
            )
        )
    if "created_date" in value:
        import capo_partnercentral_revenue_measurement.types._prelude.timestamp

        out["CreatedDate"] = (
            capo_partnercentral_revenue_measurement.types._prelude.timestamp.serialize_cbor(
                value["created_date"]
            )
        )
    if "last_modified_date" in value:
        import capo_partnercentral_revenue_measurement.types._prelude.timestamp

        out["LastModifiedDate"] = (
            capo_partnercentral_revenue_measurement.types._prelude.timestamp.serialize_cbor(
                value["last_modified_date"]
            )
        )
    if "revision" in value:
        out["Revision"] = value["revision"]
    if "latest_revision" in value:
        out["LatestRevision"] = value["latest_revision"]
    if "effective_from" in value:
        out["EffectiveFrom"] = value["effective_from"]
    if "effective_until" in value:
        out["EffectiveUntil"] = value["effective_until"]
    if "total_active_marketplace_revenue_share_allocation_count" in value:
        out["TotalActiveMarketplaceRevenueShareAllocationCount"] = value[
            "total_active_marketplace_revenue_share_allocation_count"
        ]
    if "total_marketplace_revenue_share_allocation_count" in value:
        out["TotalMarketplaceRevenueShareAllocationCount"] = value[
            "total_marketplace_revenue_share_allocation_count"
        ]
    return out


def deserialize_cbor(data: dict) -> GetMarketplaceRevenueShareOutput:
    out: GetMarketplaceRevenueShareOutput = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("Catalog") is not None:
        import capo_partnercentral_revenue_measurement.types.catalog_name

        out["catalog"] = (
            capo_partnercentral_revenue_measurement.types.catalog_name.deserialize_cbor(
                data["Catalog"]
            )
        )
    else:
        import typing

        out["catalog"] = typing.cast(
            "capo_partnercentral_revenue_measurement.types.catalog_name.CatalogName", ""
        )
    if data.get("Products") is not None:
        import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_detail_list

        out["products"] = (
            capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_detail_list.deserialize_cbor(
                data["Products"]
            )
        )
    if data.get("CreatedDate") is not None:
        import capo_partnercentral_revenue_measurement.types._prelude.timestamp

        out["created_date"] = (
            capo_partnercentral_revenue_measurement.types._prelude.timestamp.deserialize_cbor(
                data["CreatedDate"]
            )
        )
    if data.get("LastModifiedDate") is not None:
        import capo_partnercentral_revenue_measurement.types._prelude.timestamp

        out["last_modified_date"] = (
            capo_partnercentral_revenue_measurement.types._prelude.timestamp.deserialize_cbor(
                data["LastModifiedDate"]
            )
        )
    if data.get("Revision") is not None:
        out["revision"] = data["Revision"]
    if data.get("LatestRevision") is not None:
        out["latest_revision"] = data["LatestRevision"]
    if data.get("EffectiveFrom") is not None:
        out["effective_from"] = data["EffectiveFrom"]
    if data.get("EffectiveUntil") is not None:
        out["effective_until"] = data["EffectiveUntil"]
    if data.get("TotalActiveMarketplaceRevenueShareAllocationCount") is not None:
        out["total_active_marketplace_revenue_share_allocation_count"] = data[
            "TotalActiveMarketplaceRevenueShareAllocationCount"
        ]
    if data.get("TotalMarketplaceRevenueShareAllocationCount") is not None:
        out["total_marketplace_revenue_share_allocation_count"] = data[
            "TotalMarketplaceRevenueShareAllocationCount"
        ]
    return out


def redact_sensitive(value: GetMarketplaceRevenueShareOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "products" in value:
        import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_detail_list

        out["products"] = (
            capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_detail_list.redact_sensitive(
                value["products"]
            )
        )
    return out
