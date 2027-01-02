"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ProvisionedProductFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.provisioned_product_view_filter_by
    import capo_service_catalog.types.provisioned_product_view_filter_values

ProvisionedProductFilters: TypeAlias = dict[
    "capo_service_catalog.types.provisioned_product_view_filter_by.ProvisionedProductViewFilterBy",
    "capo_service_catalog.types.provisioned_product_view_filter_values.ProvisionedProductViewFilterValues",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: ProvisionedProductFilters) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_service_catalog.types.provisioned_product_view_filter_by
        import capo_service_catalog.types.provisioned_product_view_filter_values

        out[
            capo_service_catalog.types.provisioned_product_view_filter_by._serialize_aws_json_1_1(
                key
            )
        ] = capo_service_catalog.types.provisioned_product_view_filter_values._serialize_aws_json_1_1(
            value
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(input_to_serialize: ProvisionedProductFilters) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_service_catalog.types.provisioned_product_view_filter_by
        import capo_service_catalog.types.provisioned_product_view_filter_values

        out[
            capo_service_catalog.types.provisioned_product_view_filter_by._serialize_cbor(
                key
            )
        ] = capo_service_catalog.types.provisioned_product_view_filter_values._serialize_cbor(
            value
        )
    return out
