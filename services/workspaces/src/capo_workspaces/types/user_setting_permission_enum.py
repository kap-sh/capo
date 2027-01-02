"""Generated from Smithy shape ``com.amazonaws.workspaces#UserSettingPermissionEnum``."""

from typing import Literal, TypeAlias, cast

UserSettingPermissionEnum: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UserSettingPermissionEnum) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> UserSettingPermissionEnum:
    return cast(UserSettingPermissionEnum, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UserSettingPermissionEnum) -> str:
    return value


def _deserialize_cbor(data: str) -> UserSettingPermissionEnum:
    return cast(UserSettingPermissionEnum, data)
