"""Generated from Smithy shape ``com.amazonaws.mailmanager#IngressAddressListEmailAttribute``."""

from typing import Literal, TypeAlias, cast

IngressAddressListEmailAttribute: TypeAlias = Literal["RECIPIENT",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: IngressAddressListEmailAttribute) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> IngressAddressListEmailAttribute:
    return cast(IngressAddressListEmailAttribute, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IngressAddressListEmailAttribute) -> str:
    return value


def _deserialize_cbor(data: str) -> IngressAddressListEmailAttribute:
    return cast(IngressAddressListEmailAttribute, data)
