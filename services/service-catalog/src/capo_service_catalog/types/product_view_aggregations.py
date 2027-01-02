"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ProductViewAggregations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.product_view_aggregation_type
    import capo_service_catalog.types.product_view_aggregation_values

ProductViewAggregations: TypeAlias = dict[
    "capo_service_catalog.types.product_view_aggregation_type.ProductViewAggregationType",
    "capo_service_catalog.types.product_view_aggregation_values.ProductViewAggregationValues",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ProductViewAggregations:
    out: ProductViewAggregations = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_service_catalog.types.product_view_aggregation_values

        out[key] = (
            capo_service_catalog.types.product_view_aggregation_values._deserialize_aws_json_1_1(
                value
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ProductViewAggregations:
    out: ProductViewAggregations = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_service_catalog.types.product_view_aggregation_values

        out[key] = (
            capo_service_catalog.types.product_view_aggregation_values._deserialize_cbor(
                value
            )
        )
    return out
