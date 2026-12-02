"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#RevenueShareProductAccountSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_count
    import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_type


class RevenueShareProductAccountSummary(TypedDict, closed=True):
    account_type: "capo_partnercentral_revenue_measurement.types.revenue_share_product_account_type.RevenueShareProductAccountType"
    """<p>The type of account list.</p>"""
    count: "capo_partnercentral_revenue_measurement.types.revenue_share_product_account_count.RevenueShareProductAccountCount"
    """<p>The number of accounts of this type.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RevenueShareProductAccountSummary) -> dict:
    out: dict = {}
    import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_type

    out["AccountType"] = (
        capo_partnercentral_revenue_measurement.types.revenue_share_product_account_type.serialize_cbor(
            value["account_type"]
        )
    )
    out["Count"] = value["count"]
    return out


def deserialize_cbor(data: dict) -> RevenueShareProductAccountSummary:
    out: RevenueShareProductAccountSummary = {}  # type: ignore[typeddict-item]
    if data.get("AccountType") is not None:
        import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_type

        out["account_type"] = (
            capo_partnercentral_revenue_measurement.types.revenue_share_product_account_type.deserialize_cbor(
                data["AccountType"]
            )
        )
    else:
        import typing

        out["account_type"] = typing.cast(
            "capo_partnercentral_revenue_measurement.types.revenue_share_product_account_type.RevenueShareProductAccountType",
            "",
        )
    if data.get("Count") is not None:
        out["count"] = data["Count"]
    else:
        out["count"] = 0
    return out
