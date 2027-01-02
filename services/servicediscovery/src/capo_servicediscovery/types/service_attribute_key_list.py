"""Generated from Smithy shape ``com.amazonaws.servicediscovery#ServiceAttributeKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_servicediscovery.types.service_attribute_key

ServiceAttributeKeyList: TypeAlias = list[
    "capo_servicediscovery.types.service_attribute_key.ServiceAttributeKey"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ServiceAttributeKeyList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ServiceAttributeKeyList) -> list:
    return list(value)
