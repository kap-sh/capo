"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ProvisioningParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.provisioning_parameter

ProvisioningParameters: TypeAlias = list[
    "capo_service_catalog.types.provisioning_parameter.ProvisioningParameter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProvisioningParameters) -> list:
    import capo_service_catalog.types.provisioning_parameter

    out: list = []
    for item in value:
        out.append(
            capo_service_catalog.types.provisioning_parameter._serialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ProvisioningParameters) -> list:
    import capo_service_catalog.types.provisioning_parameter

    out: list = []
    for item in value:
        out.append(
            capo_service_catalog.types.provisioning_parameter._serialize_cbor(item)
        )
    return out
