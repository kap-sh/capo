"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#MarketplaceRevenueShareProductSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.marketplace_product_id
    import capo_partnercentral_revenue_measurement.types.product_code
    import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_summary_list


class MarketplaceRevenueShareProductSummary(TypedDict, closed=True):
    product_id: "capo_partnercentral_revenue_measurement.types.marketplace_product_id.MarketplaceProductId"
    """<p>The AWS Marketplace product identifier.</p>"""
    product_code: NotRequired[
        "capo_partnercentral_revenue_measurement.types.product_code.ProductCode"
    ]
    """<p>The AWS Marketplace product code, resolved by the service.</p>"""
    product_name: NotRequired["str"]
    """<p>The display name of the AWS Marketplace product, resolved by the service.</p>"""
    accounts: NotRequired[
        "capo_partnercentral_revenue_measurement.types.revenue_share_product_account_summary_list.RevenueShareProductAccountSummaryList"
    ]
    """<p>Per-type counts of the accounts associated with this product.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: MarketplaceRevenueShareProductSummary) -> dict:
    out: dict = {}
    out["ProductId"] = value["product_id"]
    if "product_code" in value:
        out["ProductCode"] = value["product_code"]
    if "product_name" in value:
        out["ProductName"] = value["product_name"]
    if "accounts" in value:
        import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_summary_list

        out["Accounts"] = (
            capo_partnercentral_revenue_measurement.types.revenue_share_product_account_summary_list.serialize_cbor(
                value["accounts"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> MarketplaceRevenueShareProductSummary:
    out: MarketplaceRevenueShareProductSummary = {}  # type: ignore[typeddict-item]
    if data.get("ProductId") is not None:
        out["product_id"] = data["ProductId"]
    else:
        out["product_id"] = ""
    if data.get("ProductCode") is not None:
        out["product_code"] = data["ProductCode"]
    if data.get("ProductName") is not None:
        out["product_name"] = data["ProductName"]
    if data.get("Accounts") is not None:
        import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_summary_list

        out["accounts"] = (
            capo_partnercentral_revenue_measurement.types.revenue_share_product_account_summary_list.deserialize_cbor(
                data["Accounts"]
            )
        )
    return out
