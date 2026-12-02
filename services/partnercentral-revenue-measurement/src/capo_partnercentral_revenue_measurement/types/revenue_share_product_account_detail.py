"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#RevenueShareProductAccountDetail``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_count
    import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_id_list
    import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_type


class RevenueShareProductAccountDetail(TypedDict, closed=True):
    account_type: "capo_partnercentral_revenue_measurement.types.revenue_share_product_account_type.RevenueShareProductAccountType"
    """<p>The type of account list.</p>"""
    count: "capo_partnercentral_revenue_measurement.types.revenue_share_product_account_count.RevenueShareProductAccountCount"
    """<p>The number of accounts of this type.</p>"""
    account_ids: "capo_partnercentral_revenue_measurement.types.revenue_share_product_account_id_list.RevenueShareProductAccountIdList"
    """<p>The full list of AWS account identifiers of this type.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RevenueShareProductAccountDetail) -> dict:
    out: dict = {}
    import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_type

    out["AccountType"] = (
        capo_partnercentral_revenue_measurement.types.revenue_share_product_account_type.serialize_cbor(
            value["account_type"]
        )
    )
    out["Count"] = value["count"]
    import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_id_list

    out["AccountIds"] = (
        capo_partnercentral_revenue_measurement.types.revenue_share_product_account_id_list.serialize_cbor(
            value["account_ids"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> RevenueShareProductAccountDetail:
    out: RevenueShareProductAccountDetail = {}  # type: ignore[typeddict-item]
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
    if data.get("AccountIds") is not None:
        import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_id_list

        out["account_ids"] = (
            capo_partnercentral_revenue_measurement.types.revenue_share_product_account_id_list.deserialize_cbor(
                data["AccountIds"]
            )
        )
    else:
        out["account_ids"] = []
    return out


def redact_sensitive(value: RevenueShareProductAccountDetail) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "account_ids" in value:
        import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_id_list

        out["account_ids"] = (
            capo_partnercentral_revenue_measurement.types.revenue_share_product_account_id_list.redact_sensitive(
                value["account_ids"]
            )
        )
    return out
