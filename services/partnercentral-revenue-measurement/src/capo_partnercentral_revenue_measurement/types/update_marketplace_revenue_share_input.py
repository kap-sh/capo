"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#UpdateMarketplaceRevenueShareInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.catalog_name
    import capo_partnercentral_revenue_measurement.types.client_token
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_identifier
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_entry_list
    import capo_partnercentral_revenue_measurement.types.revision_token


class UpdateMarketplaceRevenueShareInput(TypedDict, closed=True):
    catalog: "capo_partnercentral_revenue_measurement.types.catalog_name.CatalogName"
    """<p>The catalog that the marketplace revenue share belongs to.</p>"""
    identifier: "capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_identifier.MarketplaceRevenueShareIdentifier"
    """<p>The marketplace revenue share to update, by ID (mrs-...) or ARN.</p>"""
    client_token: NotRequired[
        "capo_partnercentral_revenue_measurement.types.client_token.ClientToken"
    ]
    """<p>A unique token to ensure idempotency of the update request.</p>"""
    revision: (
        "capo_partnercentral_revenue_measurement.types.revision_token.RevisionToken"
    )
    """<p>The current revision of the marketplace revenue share, for optimistic concurrency control. A stale value returns ConflictException with Reason REVISION_MISMATCH.</p>"""
    products: "capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_entry_list.MarketplaceRevenueShareProductEntryList"
    """<p>The complete desired set of products in the marketplace revenue share, each with its typed account lists. 0 to 25 products; an empty list closes the marketplace revenue share.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateMarketplaceRevenueShareInput) -> dict:
    out: dict = {}
    import capo_partnercentral_revenue_measurement.types.catalog_name

    out["Catalog"] = (
        capo_partnercentral_revenue_measurement.types.catalog_name.serialize_cbor(
            value["catalog"]
        )
    )
    out["Identifier"] = value["identifier"]
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["Revision"] = value["revision"]
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_entry_list

    out["Products"] = (
        capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_entry_list.serialize_cbor(
            value["products"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> UpdateMarketplaceRevenueShareInput:
    out: UpdateMarketplaceRevenueShareInput = {}  # type: ignore[typeddict-item]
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
    if data.get("Identifier") is not None:
        out["identifier"] = data["Identifier"]
    else:
        out["identifier"] = ""
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("Revision") is not None:
        out["revision"] = data["Revision"]
    else:
        out["revision"] = ""
    if data.get("Products") is not None:
        import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_entry_list

        out["products"] = (
            capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_entry_list.deserialize_cbor(
                data["Products"]
            )
        )
    else:
        out["products"] = []
    return out


def redact_sensitive(value: UpdateMarketplaceRevenueShareInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "products" in value:
        import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_entry_list

        out["products"] = (
            capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_entry_list.redact_sensitive(
                value["products"]
            )
        )
    return out
