"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ProductViewFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.product_view_filter_value

ProductViewFilterValues: TypeAlias = list[
    "capo_service_catalog.types.product_view_filter_value.ProductViewFilterValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProductViewFilterValues) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ProductViewFilterValues) -> list:
    return list(value)
