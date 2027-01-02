"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#RevenueShareProductAccountEntryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_entry

RevenueShareProductAccountEntryList: TypeAlias = list[
    "capo_partnercentral_revenue_measurement.types.revenue_share_product_account_entry.RevenueShareProductAccountEntry"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RevenueShareProductAccountEntryList) -> list:
    import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_entry

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_revenue_measurement.types.revenue_share_product_account_entry._serialize_cbor(
                item
            )
        )
    return out


def _redact_sensitive(value: RevenueShareProductAccountEntryList) -> list[Any]:
    import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_entry

    return [
        capo_partnercentral_revenue_measurement.types.revenue_share_product_account_entry._redact_sensitive(
            item
        )
        for item in value
    ]
