"""Generated from Smithy shape ``com.amazonaws.servicediscovery#ServiceAttributesMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_servicediscovery.types.service_attribute_key
    import capo_servicediscovery.types.service_attribute_value

ServiceAttributesMap: TypeAlias = dict[
    "capo_servicediscovery.types.service_attribute_key.ServiceAttributeKey",
    "capo_servicediscovery.types.service_attribute_value.ServiceAttributeValue",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: ServiceAttributesMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_1(data: dict) -> ServiceAttributesMap:
    out: ServiceAttributesMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(input_to_serialize: ServiceAttributesMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_cbor(data: dict) -> ServiceAttributesMap:
    out: ServiceAttributesMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
