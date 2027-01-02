"""Generated from Smithy shape ``com.amazonaws.directoryservice#ClientAuthenticationSettingsInfo``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service.types.client_authentication_setting_info

ClientAuthenticationSettingsInfo: TypeAlias = list[
    "capo_directory_service.types.client_authentication_setting_info.ClientAuthenticationSettingInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ClientAuthenticationSettingsInfo:
    import capo_directory_service.types.client_authentication_setting_info

    out: ClientAuthenticationSettingsInfo = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_directory_service.types.client_authentication_setting_info._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ClientAuthenticationSettingsInfo:
    import capo_directory_service.types.client_authentication_setting_info

    out: ClientAuthenticationSettingsInfo = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_directory_service.types.client_authentication_setting_info._deserialize_cbor(
                item
            )
        )
    return out
