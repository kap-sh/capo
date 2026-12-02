"""Generated from Smithy shape ``com.amazonaws.quicksight#IdpAuthorizingConfigurationDetailInput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_quicksight.errors import DeserializationError, SerializationError
from capo_quicksight.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_quicksight.types.external_idp_confidential_auth_code_authorizing_config_input
    import capo_quicksight.types.external_idp_public_auth_code_authorizing_config


class IdpAuthorizingConfigurationDetailInputExternalIdpPublicAuthCodeMember(
    TypedDict, closed=True
):
    ExternalIdpPublicAuthCode: "capo_quicksight.types.external_idp_public_auth_code_authorizing_config.ExternalIdpPublicAuthCodeAuthorizingConfig"


class IdpAuthorizingConfigurationDetailInputExternalIdpConfidentialAuthCodeMember(
    TypedDict, closed=True
):
    ExternalIdpConfidentialAuthCode: "capo_quicksight.types.external_idp_confidential_auth_code_authorizing_config_input.ExternalIdpConfidentialAuthCodeAuthorizingConfigInput"


IdpAuthorizingConfigurationDetailInput: TypeAlias = (
    IdpAuthorizingConfigurationDetailInputExternalIdpPublicAuthCodeMember
    | IdpAuthorizingConfigurationDetailInputExternalIdpConfidentialAuthCodeMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: IdpAuthorizingConfigurationDetailInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"IdpAuthorizingConfigurationDetailInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "ExternalIdpPublicAuthCode" in value:
        import capo_quicksight.types.external_idp_public_auth_code_authorizing_config

        return {
            "ExternalIdpPublicAuthCode": capo_quicksight.types.external_idp_public_auth_code_authorizing_config.serialize_json(
                value["ExternalIdpPublicAuthCode"]
            )
        }
    elif "ExternalIdpConfidentialAuthCode" in value:
        import capo_quicksight.types.external_idp_confidential_auth_code_authorizing_config_input

        return {
            "ExternalIdpConfidentialAuthCode": capo_quicksight.types.external_idp_confidential_auth_code_authorizing_config_input.serialize_json(
                value["ExternalIdpConfidentialAuthCode"]
            )
        }
    else:
        raise SerializationError(
            "IdpAuthorizingConfigurationDetailInput: no variant present"
        )


def deserialize_json(data: dict) -> IdpAuthorizingConfigurationDetailInput:
    if data.get("ExternalIdpPublicAuthCode") is not None:
        import capo_quicksight.types.external_idp_public_auth_code_authorizing_config

        return {
            "ExternalIdpPublicAuthCode": capo_quicksight.types.external_idp_public_auth_code_authorizing_config.deserialize_json(
                data["ExternalIdpPublicAuthCode"]
            )
        }
    elif data.get("ExternalIdpConfidentialAuthCode") is not None:
        import capo_quicksight.types.external_idp_confidential_auth_code_authorizing_config_input

        return {
            "ExternalIdpConfidentialAuthCode": capo_quicksight.types.external_idp_confidential_auth_code_authorizing_config_input.deserialize_json(
                data["ExternalIdpConfidentialAuthCode"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "IdpAuthorizingConfigurationDetailInput: no recognized variant key"
        )
