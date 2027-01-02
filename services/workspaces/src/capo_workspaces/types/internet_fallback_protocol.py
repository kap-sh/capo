"""Generated from Smithy shape ``com.amazonaws.workspaces#InternetFallbackProtocol``."""

from typing import Literal, TypeAlias, cast

InternetFallbackProtocol: TypeAlias = Literal["PCOIP",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InternetFallbackProtocol) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> InternetFallbackProtocol:
    return cast(InternetFallbackProtocol, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: InternetFallbackProtocol) -> str:
    return value


def _deserialize_cbor(data: str) -> InternetFallbackProtocol:
    return cast(InternetFallbackProtocol, data)
