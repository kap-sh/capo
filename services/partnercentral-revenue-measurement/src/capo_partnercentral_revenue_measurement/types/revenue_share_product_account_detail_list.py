"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#RevenueShareProductAccountDetailList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_detail

RevenueShareProductAccountDetailList: TypeAlias = list[
    "capo_partnercentral_revenue_measurement.types.revenue_share_product_account_detail.RevenueShareProductAccountDetail"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RevenueShareProductAccountDetailList:
    import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_detail

    out: RevenueShareProductAccountDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_revenue_measurement.types.revenue_share_product_account_detail._deserialize_cbor(
                item
            )
        )
    return out


def _redact_sensitive(value: RevenueShareProductAccountDetailList) -> list[Any]:
    import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_detail

    return [
        capo_partnercentral_revenue_measurement.types.revenue_share_product_account_detail._redact_sensitive(
            item
        )
        for item in value
    ]
