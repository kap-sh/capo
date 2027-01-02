"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#RevenueShareProductAccountIdList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_id

RevenueShareProductAccountIdList: TypeAlias = list[
    "capo_partnercentral_revenue_measurement.types.revenue_share_product_account_id.RevenueShareProductAccountId"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RevenueShareProductAccountIdList) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> RevenueShareProductAccountIdList:
    return [item for item in data if item is not None]


def _redact_sensitive(value: RevenueShareProductAccountIdList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
