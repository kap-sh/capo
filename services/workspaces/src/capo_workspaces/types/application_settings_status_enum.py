"""Generated from Smithy shape ``com.amazonaws.workspaces#ApplicationSettingsStatusEnum``."""

from typing import Literal, TypeAlias, cast

ApplicationSettingsStatusEnum: TypeAlias = Literal[
    "DISABLED",
    "ENABLED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ApplicationSettingsStatusEnum) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> ApplicationSettingsStatusEnum:
    return cast(ApplicationSettingsStatusEnum, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ApplicationSettingsStatusEnum) -> str:
    return value


def _deserialize_cbor(data: str) -> ApplicationSettingsStatusEnum:
    return cast(ApplicationSettingsStatusEnum, data)
