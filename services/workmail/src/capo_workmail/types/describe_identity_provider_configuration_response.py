"""Generated from Smithy shape ``com.amazonaws.workmail#DescribeIdentityProviderConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.identity_center_configuration
    import capo_workmail.types.identity_provider_authentication_mode
    import capo_workmail.types.personal_access_token_configuration


class DescribeIdentityProviderConfigurationResponse(TypedDict, closed=True):
    authentication_mode: NotRequired[
        "capo_workmail.types.identity_provider_authentication_mode.IdentityProviderAuthenticationMode"
    ]
    """<p> The authentication mode used in WorkMail.</p>"""
    identity_center_configuration: NotRequired[
        "capo_workmail.types.identity_center_configuration.IdentityCenterConfiguration"
    ]
    """<p> The details of the IAM Identity Center configuration. </p>"""
    personal_access_token_configuration: NotRequired[
        "capo_workmail.types.personal_access_token_configuration.PersonalAccessTokenConfiguration"
    ]
    """<p> The details of the Personal Access Token configuration. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribeIdentityProviderConfigurationResponse:
    out: DescribeIdentityProviderConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("AuthenticationMode") is not None:
        import capo_workmail.types.identity_provider_authentication_mode

        out["authentication_mode"] = (
            capo_workmail.types.identity_provider_authentication_mode._deserialize_aws_json_1_1(
                data["AuthenticationMode"]
            )
        )
    if data.get("IdentityCenterConfiguration") is not None:
        import capo_workmail.types.identity_center_configuration

        out["identity_center_configuration"] = (
            capo_workmail.types.identity_center_configuration._deserialize_aws_json_1_1(
                data["IdentityCenterConfiguration"]
            )
        )
    if data.get("PersonalAccessTokenConfiguration") is not None:
        import capo_workmail.types.personal_access_token_configuration

        out["personal_access_token_configuration"] = (
            capo_workmail.types.personal_access_token_configuration._deserialize_aws_json_1_1(
                data["PersonalAccessTokenConfiguration"]
            )
        )
    return out
