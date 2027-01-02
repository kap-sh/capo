"""Generated from Smithy shape ``com.amazonaws.quicksight#IdpAuthorizingConfigurationDetailUpdateInput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_quicksight.errors import SerializationError
from capo_quicksight.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_quicksight.types.external_idp_confidential_auth_code_authorizing_config_update_input
    import capo_quicksight.types.external_idp_public_auth_code_authorizing_config


class IdpAuthorizingConfigurationDetailUpdateInputExternalIdpPublicAuthCodeMember(
    TypedDict, closed=True
):
    ExternalIdpPublicAuthCode: "capo_quicksight.types.external_idp_public_auth_code_authorizing_config.ExternalIdpPublicAuthCodeAuthorizingConfig"


class IdpAuthorizingConfigurationDetailUpdateInputExternalIdpConfidentialAuthCodeMember(
    TypedDict, closed=True
):
    ExternalIdpConfidentialAuthCode: "capo_quicksight.types.external_idp_confidential_auth_code_authorizing_config_update_input.ExternalIdpConfidentialAuthCodeAuthorizingConfigUpdateInput"


IdpAuthorizingConfigurationDetailUpdateInput: TypeAlias = (
    IdpAuthorizingConfigurationDetailUpdateInputExternalIdpPublicAuthCodeMember
    | IdpAuthorizingConfigurationDetailUpdateInputExternalIdpConfidentialAuthCodeMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: IdpAuthorizingConfigurationDetailUpdateInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"IdpAuthorizingConfigurationDetailUpdateInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "ExternalIdpPublicAuthCode" in value:
        import capo_quicksight.types.external_idp_public_auth_code_authorizing_config

        return {
            "ExternalIdpPublicAuthCode": capo_quicksight.types.external_idp_public_auth_code_authorizing_config._serialize_json(
                value["ExternalIdpPublicAuthCode"]
            )
        }
    elif "ExternalIdpConfidentialAuthCode" in value:
        import capo_quicksight.types.external_idp_confidential_auth_code_authorizing_config_update_input

        return {
            "ExternalIdpConfidentialAuthCode": capo_quicksight.types.external_idp_confidential_auth_code_authorizing_config_update_input._serialize_json(
                value["ExternalIdpConfidentialAuthCode"]
            )
        }
    else:
        raise SerializationError(
            "IdpAuthorizingConfigurationDetailUpdateInput: no variant present"
        )
