"""Generated from Smithy shape ``com.amazonaws.appstream#ThemeState``."""

from typing import Literal, TypeAlias, cast

ThemeState: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ThemeState) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> ThemeState:
    return cast(ThemeState, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ThemeState) -> str:
    return value


def _deserialize_cbor(data: str) -> ThemeState:
    return cast(ThemeState, data)
