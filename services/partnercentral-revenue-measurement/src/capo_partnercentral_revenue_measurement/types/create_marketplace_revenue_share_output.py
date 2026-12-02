"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#CreateMarketplaceRevenueShareOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_partnercentral_revenue_measurement.types.catalog_name
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_arn
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_id
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_summary_list
    import capo_partnercentral_revenue_measurement.types.revision_token


class CreateMarketplaceRevenueShareOutput(TypedDict, closed=True):
    id: NotRequired[
        "capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_id.MarketplaceRevenueShareId"
    ]
    """<p>The unique identifier of the newly created marketplace revenue share, short ID form (mrs-...).</p>"""
    arn: "capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_arn.MarketplaceRevenueShareArn"
    """<p>The Amazon Resource Name (ARN) of the newly created marketplace revenue share.</p>"""
    catalog: NotRequired[
        "capo_partnercentral_revenue_measurement.types.catalog_name.CatalogName"
    ]
    """<p>The catalog that the marketplace revenue share belongs to.</p>"""
    products: NotRequired[
        "capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_summary_list.MarketplaceRevenueShareProductSummaryList"
    ]
    """<p>The products in the newly created marketplace revenue share, each with per-type account counts.</p>"""
    created_date: NotRequired["datetime.datetime"]
    """<p>The date when the marketplace revenue share was created.</p>"""
    last_modified_date: NotRequired["datetime.datetime"]
    """<p>The date when the marketplace revenue share was last modified.</p>"""
    revision: NotRequired[
        "capo_partnercentral_revenue_measurement.types.revision_token.RevisionToken"
    ]
    """<p>The revision of the newly created marketplace revenue share.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateMarketplaceRevenueShareOutput) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    out["Arn"] = value["arn"]
    if "catalog" in value:
        import capo_partnercentral_revenue_measurement.types.catalog_name

        out["Catalog"] = (
            capo_partnercentral_revenue_measurement.types.catalog_name.serialize_cbor(
                value["catalog"]
            )
        )
    if "products" in value:
        import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_summary_list

        out["Products"] = (
            capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_summary_list.serialize_cbor(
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
    return out


def deserialize_cbor(data: dict) -> CreateMarketplaceRevenueShareOutput:
    out: CreateMarketplaceRevenueShareOutput = {}  # type: ignore[typeddict-item]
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
    if data.get("Products") is not None:
        import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_summary_list

        out["products"] = (
            capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_summary_list.deserialize_cbor(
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
    return out
