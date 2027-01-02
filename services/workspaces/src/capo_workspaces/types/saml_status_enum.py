"""Generated from Smithy shape ``com.amazonaws.workspaces#SamlStatusEnum``."""

from typing import Literal, TypeAlias, cast

SamlStatusEnum: TypeAlias = Literal[
    "DISABLED",
    "ENABLED",
    "ENABLED_WITH_DIRECTORY_LOGIN_FALLBACK",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SamlStatusEnum) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> SamlStatusEnum:
    return cast(SamlStatusEnum, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SamlStatusEnum) -> str:
    return value


def _deserialize_cbor(data: str) -> SamlStatusEnum:
    return cast(SamlStatusEnum, data)
