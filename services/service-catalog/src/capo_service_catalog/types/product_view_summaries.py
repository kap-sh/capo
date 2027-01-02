"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ProductViewSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.product_view_summary

ProductViewSummaries: TypeAlias = list[
    "capo_service_catalog.types.product_view_summary.ProductViewSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ProductViewSummaries:
    import capo_service_catalog.types.product_view_summary

    out: ProductViewSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.product_view_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ProductViewSummaries:
    import capo_service_catalog.types.product_view_summary

    out: ProductViewSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.product_view_summary._deserialize_cbor(item)
        )
    return out
