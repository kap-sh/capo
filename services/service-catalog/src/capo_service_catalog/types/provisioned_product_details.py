"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ProvisionedProductDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.provisioned_product_detail

ProvisionedProductDetails: TypeAlias = list[
    "capo_service_catalog.types.provisioned_product_detail.ProvisionedProductDetail"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ProvisionedProductDetails:
    import capo_service_catalog.types.provisioned_product_detail

    out: ProvisionedProductDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.provisioned_product_detail._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ProvisionedProductDetails:
    import capo_service_catalog.types.provisioned_product_detail

    out: ProvisionedProductDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.provisioned_product_detail._deserialize_cbor(
                item
            )
        )
    return out
