"""Generated from Smithy shape ``com.amazonaws.quicksight#IdpAuthorizingConfigurationDetail``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_quicksight.errors import DeserializationError
from capo_quicksight.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_quicksight.types.external_idp_confidential_auth_code_authorizing_config
    import capo_quicksight.types.external_idp_public_auth_code_authorizing_config


class IdpAuthorizingConfigurationDetailExternalIdpPublicAuthCodeMember(
    TypedDict, closed=True
):
    ExternalIdpPublicAuthCode: "capo_quicksight.types.external_idp_public_auth_code_authorizing_config.ExternalIdpPublicAuthCodeAuthorizingConfig"


class IdpAuthorizingConfigurationDetailExternalIdpConfidentialAuthCodeMember(
    TypedDict, closed=True
):
    ExternalIdpConfidentialAuthCode: "capo_quicksight.types.external_idp_confidential_auth_code_authorizing_config.ExternalIdpConfidentialAuthCodeAuthorizingConfig"


IdpAuthorizingConfigurationDetail: TypeAlias = (
    IdpAuthorizingConfigurationDetailExternalIdpPublicAuthCodeMember
    | IdpAuthorizingConfigurationDetailExternalIdpConfidentialAuthCodeMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IdpAuthorizingConfigurationDetail:
    if data.get("ExternalIdpPublicAuthCode") is not None:
        import capo_quicksight.types.external_idp_public_auth_code_authorizing_config

        return {
            "ExternalIdpPublicAuthCode": capo_quicksight.types.external_idp_public_auth_code_authorizing_config._deserialize_json(
                data["ExternalIdpPublicAuthCode"]
            )
        }
    elif data.get("ExternalIdpConfidentialAuthCode") is not None:
        import capo_quicksight.types.external_idp_confidential_auth_code_authorizing_config

        return {
            "ExternalIdpConfidentialAuthCode": capo_quicksight.types.external_idp_confidential_auth_code_authorizing_config._deserialize_json(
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
            "IdpAuthorizingConfigurationDetail: no recognized variant key"
        )
