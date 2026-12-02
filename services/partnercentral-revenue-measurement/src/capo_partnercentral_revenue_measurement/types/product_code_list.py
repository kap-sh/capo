"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#ProductCodeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.product_code

ProductCodeList: TypeAlias = list[
    "capo_partnercentral_revenue_measurement.types.product_code.ProductCode"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ProductCodeList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> ProductCodeList:
    return [item for item in data if item is not None]
