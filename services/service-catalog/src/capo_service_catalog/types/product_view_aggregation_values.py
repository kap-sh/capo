"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ProductViewAggregationValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.product_view_aggregation_value

ProductViewAggregationValues: TypeAlias = list[
    "capo_service_catalog.types.product_view_aggregation_value.ProductViewAggregationValue"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ProductViewAggregationValues:
    import capo_service_catalog.types.product_view_aggregation_value

    out: ProductViewAggregationValues = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.product_view_aggregation_value._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ProductViewAggregationValues:
    import capo_service_catalog.types.product_view_aggregation_value

    out: ProductViewAggregationValues = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.product_view_aggregation_value._deserialize_cbor(
                item
            )
        )
    return out
