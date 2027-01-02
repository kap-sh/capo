"""Generated from Smithy shape ``com.amazonaws.appstream#AccessEndpointType``."""

from typing import Literal, TypeAlias, cast

AccessEndpointType: TypeAlias = Literal["STREAMING",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AccessEndpointType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> AccessEndpointType:
    return cast(AccessEndpointType, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AccessEndpointType) -> str:
    return value


def _deserialize_cbor(data: str) -> AccessEndpointType:
    return cast(AccessEndpointType, data)
