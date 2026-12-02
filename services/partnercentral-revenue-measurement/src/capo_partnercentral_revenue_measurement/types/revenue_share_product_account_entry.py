"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#RevenueShareProductAccountEntry``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_id_list
    import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_type


class RevenueShareProductAccountEntry(TypedDict, closed=True):
    account_type: "capo_partnercentral_revenue_measurement.types.revenue_share_product_account_type.RevenueShareProductAccountType"
    """<p>The type of account list.</p>"""
    account_ids: "capo_partnercentral_revenue_measurement.types.revenue_share_product_account_id_list.RevenueShareProductAccountIdList"
    """<p>The AWS account identifiers for this type. Each ID must be a 12-digit AWS account ID. Account ownership is verified after the request is accepted.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RevenueShareProductAccountEntry) -> dict:
    out: dict = {}
    import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_type

    out["AccountType"] = (
        capo_partnercentral_revenue_measurement.types.revenue_share_product_account_type.serialize_cbor(
            value["account_type"]
        )
    )
    import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_id_list

    out["AccountIds"] = (
        capo_partnercentral_revenue_measurement.types.revenue_share_product_account_id_list.serialize_cbor(
            value["account_ids"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> RevenueShareProductAccountEntry:
    out: RevenueShareProductAccountEntry = {}  # type: ignore[typeddict-item]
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


def redact_sensitive(value: RevenueShareProductAccountEntry) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "account_ids" in value:
        import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_id_list

        out["account_ids"] = (
            capo_partnercentral_revenue_measurement.types.revenue_share_product_account_id_list.redact_sensitive(
                value["account_ids"]
            )
        )
    return out
