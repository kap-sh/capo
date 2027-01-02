"""Generated from Smithy shape ``com.amazonaws.appstream#AuthenticationType``."""

from typing import Literal, TypeAlias, cast

AuthenticationType: TypeAlias = Literal[
    "API",
    "SAML",
    "USERPOOL",
    "AWS_AD",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AuthenticationType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> AuthenticationType:
    return cast(AuthenticationType, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AuthenticationType) -> str:
    return value


def _deserialize_cbor(data: str) -> AuthenticationType:
    return cast(AuthenticationType, data)
