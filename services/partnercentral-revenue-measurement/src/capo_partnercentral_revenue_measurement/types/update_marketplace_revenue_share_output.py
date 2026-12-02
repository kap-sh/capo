"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#UpdateMarketplaceRevenueShareOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_arn
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_id
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_summary_list
    import capo_partnercentral_revenue_measurement.types.revision_token


class UpdateMarketplaceRevenueShareOutput(TypedDict, closed=True):
    id: "capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_id.MarketplaceRevenueShareId"
    """<p>The unique identifier of the updated marketplace revenue share, short ID form (mrs-...).</p>"""
    arn: "capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_arn.MarketplaceRevenueShareArn"
    """<p>The Amazon Resource Name (ARN) of the updated marketplace revenue share.</p>"""
    products: "capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_summary_list.MarketplaceRevenueShareProductSummaryList"
    """<p>The products in the marketplace revenue share after the update, each with per-type account counts. Empty when the marketplace revenue share is closed.</p>"""
    last_modified_date: "datetime.datetime"
    """<p>The date when the marketplace revenue share was last modified.</p>"""
    latest_revision: (
        "capo_partnercentral_revenue_measurement.types.revision_token.RevisionToken"
    )
    """<p>The latest revision of the marketplace revenue share after the update.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateMarketplaceRevenueShareOutput) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Arn"] = value["arn"]
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_summary_list

    out["Products"] = (
        capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_summary_list.serialize_cbor(
            value["products"]
        )
    )
    import capo_partnercentral_revenue_measurement.types._prelude.timestamp

    out["LastModifiedDate"] = (
        capo_partnercentral_revenue_measurement.types._prelude.timestamp.serialize_cbor(
            value["last_modified_date"]
        )
    )
    out["LatestRevision"] = value["latest_revision"]
    return out


def deserialize_cbor(data: dict) -> UpdateMarketplaceRevenueShareOutput:
    out: UpdateMarketplaceRevenueShareOutput = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("Products") is not None:
        import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_summary_list

        out["products"] = (
            capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_summary_list.deserialize_cbor(
                data["Products"]
            )
        )
    else:
        out["products"] = []
    if data.get("LastModifiedDate") is not None:
        import capo_partnercentral_revenue_measurement.types._prelude.timestamp

        out["last_modified_date"] = (
            capo_partnercentral_revenue_measurement.types._prelude.timestamp.deserialize_cbor(
                data["LastModifiedDate"]
            )
        )
    else:
        import datetime

        out["last_modified_date"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("LatestRevision") is not None:
        out["latest_revision"] = data["LatestRevision"]
    else:
        out["latest_revision"] = ""
    return out
