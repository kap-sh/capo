"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ProvisionedProductProperties``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.property_key
    import capo_service_catalog.types.property_value

ProvisionedProductProperties: TypeAlias = dict[
    "capo_service_catalog.types.property_key.PropertyKey",
    "capo_service_catalog.types.property_value.PropertyValue",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: ProvisionedProductProperties) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_service_catalog.types.property_key

        out[capo_service_catalog.types.property_key._serialize_aws_json_1_1(key)] = (
            value
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ProvisionedProductProperties:
    out: ProvisionedProductProperties = {}
    for key, value in data.items():
        import capo_service_catalog.types.property_key

        if value is None:
            continue
        out[capo_service_catalog.types.property_key._deserialize_aws_json_1_1(key)] = (
            value
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(input_to_serialize: ProvisionedProductProperties) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_service_catalog.types.property_key

        out[capo_service_catalog.types.property_key._serialize_cbor(key)] = value
    return out


def _deserialize_cbor(data: dict) -> ProvisionedProductProperties:
    out: ProvisionedProductProperties = {}
    for key, value in data.items():
        import capo_service_catalog.types.property_key

        if value is None:
            continue
        out[capo_service_catalog.types.property_key._deserialize_cbor(key)] = value
    return out
