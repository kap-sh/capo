"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#MarketplaceRevenueShareProductEntry``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.marketplace_product_identifier
    import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_entry_list


class MarketplaceRevenueShareProductEntry(TypedDict, closed=True):
    product_id: "capo_partnercentral_revenue_measurement.types.marketplace_product_identifier.MarketplaceProductIdentifier"
    """<p>The AWS Marketplace product ID or product ARN. The share stores and returns the product ID.</p>"""
    accounts: NotRequired[
        "capo_partnercentral_revenue_measurement.types.revenue_share_product_account_entry_list.RevenueShareProductAccountEntryList"
    ]
    """<p>The typed account lists for this product. Omit to have the service determine the accounts. At most one entry per type; each entry must carry at least one account. An empty list is the same as omitting the field.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: MarketplaceRevenueShareProductEntry) -> dict:
    out: dict = {}
    out["ProductId"] = value["product_id"]
    if "accounts" in value:
        import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_entry_list

        out["Accounts"] = (
            capo_partnercentral_revenue_measurement.types.revenue_share_product_account_entry_list._serialize_cbor(
                value["accounts"]
            )
        )
    return out


def _redact_sensitive(value: MarketplaceRevenueShareProductEntry) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "accounts" in value:
        import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_entry_list

        out["accounts"] = (
            capo_partnercentral_revenue_measurement.types.revenue_share_product_account_entry_list._redact_sensitive(
                value["accounts"]
            )
        )
    return out
