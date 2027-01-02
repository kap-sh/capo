"""Generated from Smithy shape ``com.amazonaws.sagemaker#IdentityProviderOAuthSettings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.identity_provider_o_auth_setting

IdentityProviderOAuthSettings: TypeAlias = list[
    "capo_sagemaker.types.identity_provider_o_auth_setting.IdentityProviderOAuthSetting"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IdentityProviderOAuthSettings) -> list:
    import capo_sagemaker.types.identity_provider_o_auth_setting

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.identity_provider_o_auth_setting._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> IdentityProviderOAuthSettings:
    import capo_sagemaker.types.identity_provider_o_auth_setting

    out: IdentityProviderOAuthSettings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.identity_provider_o_auth_setting._deserialize_aws_json_1_1(
                item
            )
        )
    return out
